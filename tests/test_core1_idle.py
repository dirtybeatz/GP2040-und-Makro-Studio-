import pathlib
import subprocess
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class Core1IdleTest(unittest.TestCase):
    def test_idle_only_when_no_work_is_registered(self):
        fixture = r"""
#include <cassert>

struct Stop {};
struct USBListener {};
struct GPAddon { virtual ~GPAddon() = default; };
struct DisplayAddon : GPAddon {};
struct NeoPicoLEDAddon : GPAddon {};
struct PlayerLEDAddon : GPAddon {};
struct BoardLedAddon : GPAddon {};
struct BuzzerSpeakerAddon : GPAddon {};
struct DRV8833RumbleAddon : GPAddon {};
struct ReactiveLEDAddon : GPAddon {};

extern bool loadAddon;
extern int waits, preprocessCalls, processCalls, driverCalls;

struct GPDriver {
    bool work;
    explicit GPDriver(bool work) : work(work) {}
    void initializeAux() {}
    USBListener* get_usb_auth_listener() { return nullptr; }
    bool hasAuxWork() const { return work; }
    void processAux() { ++driverCalls; throw Stop{}; }
};

struct DriverManager {
    GPDriver* driver = nullptr;
    static DriverManager& getInstance() { static DriverManager m; return m; }
    GPDriver* getDriver() { return driver; }
};

struct USBHostManager {
    static USBHostManager& getInstance() { static USBHostManager m; return m; }
    void pushListener(USBListener*) {}
};

struct AddonManager {
    int count = 0;
    void LoadAddon(GPAddon* addon) { if (loadAddon) ++count; delete addon; }
    bool empty() const { return count == 0; }
    void PreprocessAddons() { ++preprocessCalls; }
    void ProcessAddons() {
        ++processCalls;
        if (!DriverManager::getInstance().driver) throw Stop{};
    }
};

class GP2040Aux {
public:
    GP2040Aux();
    ~GP2040Aux();
    void setup();
    void run();
private:
    GPDriver* inputDriver;
    bool isReady;
    AddonManager addons;
};

inline void __wfe() { ++waits; throw Stop{}; }
"""
        main = r"""
bool loadAddon = false;
int waits = 0, preprocessCalls = 0, processCalls = 0, driverCalls = 0;

void check(GPDriver* driver, bool addon, bool shouldWait) {
    DriverManager::getInstance().driver = driver;
    loadAddon = addon;
    waits = preprocessCalls = processCalls = driverCalls = 0;
    GP2040Aux core;
    core.setup();
    try { core.run(); } catch (const Stop&) {}
    assert(waits == (shouldWait ? 1 : 0));
    assert(preprocessCalls == (shouldWait ? 0 : 1));
    assert(processCalls == (shouldWait ? 0 : 1));
    assert(driverCalls == (!shouldWait && driver ? 1 : 0));
}

int main() {
    GPDriver noWork(false);
    GPDriver work(true);
    check(nullptr, false, true);
    check(&noWork, false, true);
    check(&work, false, false);
    check(&noWork, true, false);
    check(&work, true, false);
    check(nullptr, true, false);
}
"""
        headers = [
            "gp2040aux.h", "gamepad.h", "drivermanager.h", "storagemanager.h",
            "usbhostmanager.h", "hardware/sync.h",
            *(f"addons/{name}.h" for name in (
                "board_led", "buzzerspeaker", "display", "pleds",
                "neopicoleds", "reactiveleds", "drv8833_rumble",
            )),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory)
            (path / "fixture.h").write_text("#pragma once\n" + fixture)
            for header in headers:
                file = path / header
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text('#include "fixture.h"\n')
            (path / "main.cpp").write_text('#include "fixture.h"\n' + main)
            executable = path / "test"
            subprocess.run(
                ["g++", "-std=c++17", "-I", str(path),
                 str(ROOT / "src/gp2040aux.cpp"), str(path / "main.cpp"),
                 "-o", str(executable)],
                check=True,
            )
            subprocess.run([str(executable)], check=True)

    def test_driver_work_is_conservative_by_default(self):
        source = r"""
#include <cassert>
#include <cstdint>
#define _GAMEPAD_H_
#define _USBLISTENER_H_
#define _TUSB_CONFIG_H_
class USBListener;
#include "gpdriver.h"

template<typename Base> struct Driver : Base {
    void initialize() override {}
    void initializeAux() override {}
    bool process(Gamepad*) override { return false; }
    uint16_t get_report(uint8_t, hid_report_type_t, uint8_t*, uint16_t) override { return 0; }
    void set_report(uint8_t, hid_report_type_t, uint8_t const*, uint16_t) override {}
    bool vendor_control_xfer_cb(uint8_t, uint8_t, tusb_control_request_t const*) override { return false; }
    const uint16_t* get_descriptor_string_cb(uint8_t, uint16_t) override { return nullptr; }
    const uint8_t* get_descriptor_device_cb() override { return nullptr; }
    const uint8_t* get_hid_descriptor_report_cb(uint8_t) override { return nullptr; }
    const uint8_t* get_descriptor_configuration_cb(uint8_t) override { return nullptr; }
    const uint8_t* get_descriptor_device_qualifier_cb() override { return nullptr; }
    uint16_t GetJoystickMidValue() override { return 0; }
    USBListener* get_usb_auth_listener() override { return nullptr; }
};

struct ActiveDriver : Driver<GPDriver> {
    void processAux() override {}
};

int main() {
    ActiveDriver active;
    Driver<GPDriverNoAux> idle;
    GPDriver* driver = &active;
    assert(driver->hasAuxWork());
    driver = &idle;
    assert(!driver->hasAuxWork());
    driver->processAux();
}
"""
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory)
            for name in ("enums.pb.h", "tusb_config.h", "class/hid/hid.h"):
                file = path / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.touch()
            (path / "tusb.h").write_text(
                "using hid_report_type_t = int;\nstruct tusb_control_request_t {};\n"
            )
            private = path / "device/usbd_pvt.h"
            private.parent.mkdir(parents=True, exist_ok=True)
            private.write_text("struct usbd_class_driver_t {};\n")
            (path / "main.cpp").write_text(source)
            executable = path / "test"
            subprocess.run(
                ["g++", "-std=c++17", "-I", str(path), "-I", str(ROOT / "headers"),
                 str(path / "main.cpp"), "-o", str(executable)],
                check=True,
            )
            subprocess.run([str(executable)], check=True)
            (path / "main.cpp").write_text(
                source + "\nstruct Invalid : GPDriverNoAux { void processAux() override {} };\n"
            )
            result = subprocess.run(
                ["g++", "-std=c++17", "-fsyntax-only", "-I", str(path),
                 "-I", str(ROOT / "headers"), str(path / "main.cpp")],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("final", result.stderr)


if __name__ == "__main__":
    unittest.main()
