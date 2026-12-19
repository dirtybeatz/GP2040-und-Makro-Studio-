/*
 * Copyright (c) 2001-2003 Swedish Institute of Computer Science.
 * All rights reserved.
 *
 * Redistribution and use in source and binary forms, with or without modification,
 * are permitted provided that the following conditions are met:
 *
 * 1. Redistributions of source code must retain the above copyright notice,
 *    this list of conditions and the following disclaimer.
 * 2. Redistributions in binary form must reproduce the above copyright notice,
 *    this list of conditions and the following disclaimer in the documentation
 *    and/or other materials provided with the distribution.
 * 3. The name of the author may not be used to endorse or promote products
 *    derived from this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR IMPLIED
 * WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
 * MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT
 * SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
 * EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT
 * OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
 * INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
 * CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING
 * IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY
 * OF SUCH DAMAGE.
 *
 * This file is part of the lwIP TCP/IP stack.
 *
 * Author: Simon Goldschmidt
 *
 */
#ifndef __LWIPOPTS_H__
#define __LWIPOPTS_H__

/* Plattform-Weiche: RP2350 (Pico 2 / Pico 2 W) vs. RP2040 (FlatboxRev4, Haute42COSMOX)
 * Funktioniert auch ohne vorheriges #include "pico/platform.h". */
#if (defined(PICO_RP2350) && PICO_RP2350) || defined(__ARM_ARCH_8M_MAIN__) || defined(__ARM_ARCH_8M_BASE__)
#define GP2040_LWIP_RP2350              1
#else
#define GP2040_LWIP_RP2350              0
#endif

/* Prevent having to link sys_arch.c (we don't test the API layers in unit tests) */
#define NO_SYS                          1
#define MEM_ALIGNMENT                   4

/* Release: 0 fuer Performance und Stabilitaet.
 * Bei Verdacht auf Speicherueberschreiber zum Debuggen kurzzeitig auf 1 setzen (prueft bei free). */
#define MEMP_OVERFLOW_CHECK             0

#define LWIP_RAW                        0
#define LWIP_NETCONN                    0
#define LWIP_SOCKET                     0
#define LWIP_DHCP                       0
#define LWIP_ICMP                       1
#define LWIP_UDP                        1
#define LWIP_TCP                        1
#define ETH_PAD_SIZE                    0
#define LWIP_IP_ACCEPT_UDP_PORT(p)      ((p) == PP_NTOHS(67))

#define TCP_MSS                         (1500 /*mtu*/ - 20 /*iphdr*/ - 20 /*tcphdr*/)

#if GP2040_LWIP_RP2350
/* Pico 2 / Pico 2 W (RP2350, ~520 KB SRAM): Reserven fuer ~446-KB-JS-Bundle & 16-Makro-Transfers */
#define MEM_SIZE                        (32 * 1024)
#define MEMP_NUM_PBUF                   32
#define PBUF_POOL_SIZE                  24
#define MEMP_NUM_TCP_PCB                16
#define MEMP_NUM_TCP_PCB_LISTEN         8
#define TCP_WND                         (8 * TCP_MSS)
#define TCP_SND_BUF                     (8 * TCP_MSS)
#define TCP_SND_QUEUELEN                ((4 * (TCP_SND_BUF)) / (TCP_MSS))
#define MEMP_NUM_TCP_SEG                64
#else
/* RP2040-Boards (264 KB SRAM): spuerbar bessere Puffer bei knappem RAM-Budget */
#define MEM_SIZE                        (12 * 1024)
#define MEMP_NUM_PBUF                   16
#define PBUF_POOL_SIZE                  16
#define MEMP_NUM_TCP_PCB                10
#define MEMP_NUM_TCP_PCB_LISTEN         6
#define TCP_WND                         (4 * TCP_MSS)
#define TCP_SND_BUF                     (4 * TCP_MSS)
#define TCP_SND_QUEUELEN                ((4 * (TCP_SND_BUF)) / (TCP_MSS))
#define MEMP_NUM_TCP_SEG                32
#endif

#define ETHARP_SUPPORT_STATIC_ENTRIES   1

#define LWIP_HTTPD_CGI                  0
#define LWIP_HTTPD_SSI                  0
#define LWIP_HTTPD_CGI_SSI              0
#define LWIP_HTTPD_SSI_INCLUDE_TAG      0
#define LWIP_HTTPD_CUSTOM_FILES         1
#define LWIP_HTTPD_SUPPORT_POST         1
#define LWIP_HTTPD_SUPPORT_V09          0
#define LWIP_HTTPD_SUPPORT_11_KEEPALIVE 0 /* Causes lockups with CGI requests */
#define LWIP_HTTPD_ABORT_ON_CLOSE_MEM_ERROR 0

/* Hinweis: LWIP_HTTPD_POST_MAX_PAYLOAD_LEN bleibt hier bewusst ausgelassen,
 * da Patch 02 es direkt in src/webconfig.cpp setzt (vermeidet Redefinition-Konflikte). */

#define LWIP_SINGLE_NETIF               1

#endif /* __LWIPOPTS_H__ */
