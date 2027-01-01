---
title: "if_sn(4)"
name: "if_sn"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_sn/"
description: "sn – Ethernet driver for SMC91Cxx based cards"
---

<p><code>sn</code> – Ethernet driver for SMC91Cxx based cards</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sn</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_sn_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>sn</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>sn</code> device driver supports SMC91Cxx based ISA and PCMCIA cards.</p> <h2>HARDWARE</h2>
<p>The <code>sn</code> driver supports SMC91Cxx based ISA and PCMCIA cards including:</p>

<ul> <li>3Com Megahertz X-Jack Ethernet PC Card XJ10BT, XJ10BC</li> <li>3Com Megahertz XJEM and CCEM series: CCEM3288C, CCEM3288T, CCEM3336, CEM3336C, CCEM3336T, XJEM1144C, XJEM1144T, XJEM3288C, XJEM3288T, XJEM3336</li> <li>Farallon EtherMac PC Card 595a</li> <li>Motorola Mariner Ethernet/Modem PC Card</li> <li>Ositech Seven of Diamonds Ethernet PC Card</li> <li>Ositech Jack of Hearts Ethernet/Modem PC Card</li> <li>Psion Gold Card Netglobal Ethernet PC Card</li> <li>Psion Gold Card Netglobal 10/100 Fast Ethernet PC Card</li> <li>Psion Gold Card Netglobal 56k+10Mb Ethernet PC Card</li> <li>SMC EZEther PC Card (8020BT)</li> <li>SMC EZEther PC Card (8020T)</li>
</ul>
<p>The <code>sn</code> driver supports the SMC 91C90, SMC 91C92, SMC 91C94, SMC 91C95, SMC 91C96, SMC91C100 and SMC 91C100FD chips from SMC.</p>
<p>The Farallon EtherWave and EtherMac card came in two varieties. The ep(4) driver supports the 595 and 895 cards. These cards have the blue arrow on the front along with a 3Com logo. The Farallon 595a cards, which have a red arrow on the front, are also called EtherWave and EtherMac. They are supported by the <code>sn</code> driver.</p> <h2>SEE ALSO</h2>
<p>ed(4), ep(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ng_ether(4), vx(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>sn</code> device driver appeared in FreeBSD 4.0.</p>
