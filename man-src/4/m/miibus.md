---
title: "miibus(4)"
name: "miibus"
section: "4"
letter: "m"
url: "/docs/linux/man/4-miibus/"
description: "miibus – IEEE 802.3 Media Independent Interface network bus"
---

<p><code>miibus</code> – IEEE 802.3 Media Independent Interface network bus</p> <h2>SYNOPSIS</h2>
<pre><code>For most network interface cards (NIC):
device miibus</code></pre><h2>DESCRIPTION</h2>
<p>The <code>miibus</code> driver provides an interconnection between the Media Access Control (MAC) sublayer, the Physical Layer entities (PHY), Station Management (STA) entities, and the PHY Layer as defined by the IEEE 802.3 Standard.</p>
<p>The <code>miibus</code> layer allows network device drivers to share common support code for various external PHY devices. Most 10/100 network interface cards either use an MII transceiver or have built-in transceivers that can be programmed using an MII interface. The <code>miibus</code> driver currently handles all of the media detection, selection, and reporting using the ifmedia interface. A generic driver has been included for all PHYs that are not handled by a specific driver, this is possible because all 10/100 PHYs implement the same general register set along with their vendor specific register set.</p>
<p>The following network device drivers use the <code>miibus</code> interface:</p>

<dl> 
<dt>ae(4)</dt> 
<dd>Attansic/Atheros L2 Fast Ethernet</dd> 
<dt>age(4)</dt> 
<dd>Attansic/Atheros L1 Gigabit Ethernet</dd> 
<dt>alc(4)</dt> 
<dd>Atheros AR8131/AR8132 PCIe Ethernet</dd> 
<dt>ale(4)</dt> 
<dd>Atheros AR8121/AR8113/AR8114 PCIe Ethernet</dd> 
<dt>aue(4)</dt> 
<dd>ADMtek USB Ethernet</dd> 
<dt>axe(4)</dt> 
<dd>ASIX Electronics AX88172 USB Ethernet</dd> 
<dt>axge(4)</dt> 
<dd>ASIX Electronics AX88178A/AX88179 USB Ethernet</dd> 
<dt>bce(4)</dt> 
<dd>Broadcom NetXtreme II Gigabit Ethernet</dd> 
<dt>bfe(4)</dt> 
<dd>Broadcom BCM4401 Ethernet</dd> 
<dt>bge(4)</dt> 
<dd>Broadcom BCM570xx Gigabit Ethernet</dd> 
<dt>cas(4)</dt> 
<dd>Sun Cassini/Cassini+ and National Semiconductor DP83065 Saturn</dd> 
<dt>dc(4)</dt> 
<dd>DEC/Intel 21143 and various workalikes</dd> 
<dt>ed(4)</dt> 
<dd>NE[12]000, SMC Ultra, 3c503, DS8390 cards</dd> 
<dt>et(4)</dt> 
<dd>Agere ET1310 Gigabit Ethernet</dd> 
<dt>fxp(4)</dt> 
<dd>Intel EtherExpress PRO/100B</dd> 
<dt>gem(4)</dt> 
<dd>Sun ERI, Sun GEM and Apple GMAC Ethernet</dd> 
<dt>hme(4)</dt> 
<dd>Sun HME Ethernet</dd> 
<dt>jme(4)</dt> 
<dd>JMicron JMC250 Gigabit/JMC260 Fast Ethernet</dd> 
<dt>lge(4)</dt> 
<dd>Level 1 LXT1001 NetCellerator Gigabit Ethernet</dd> 
<dt>msk(4)</dt> 
<dd>Marvell/SysKonnect Yukon II Gigabit Ethernet</dd> 
<dt>nfe(4)</dt> 
<dd>NVIDIA nForce MCP Networking Adapter</dd> 
<dt>nge(4)</dt> 
<dd>National Semiconductor DP83820/DP83821 Gigabit Ethernet</dd> 
<dt>pcn(4)</dt> 
<dd>AMD Am79C97x PCI 10/100</dd> 
<dt>re(4)</dt> 
<dd>RealTek 8139C+/8169/8169S/8110S</dd> 
<dt>rl(4)</dt> 
<dd>RealTek 8129/8139</dd> 
<dt>rue(4)</dt> 
<dd>RealTek RTL8150 USB To Fast Ethernet</dd> 
<dt>sf(4)</dt> 
<dd>Adaptec AIC-6915</dd> 
<dt>sge(4)</dt> 
<dd>Silicon Integrated Systems SiS190/191 Ethernet</dd> 
<dt><a href="/docs/linux/man/4-sis/">sis</a>(4)</dt> 
<dd>Silicon Integrated Systems SiS 900/SiS 7016</dd> 
<dt>sk(4)</dt> 
<dd>SysKonnect SK-984x and SK-982x Gigabit Ethernet</dd> 
<dt>smsc(4)</dt> 
<dd>SMSC LAN9xxx USB Fast Ethernet</dd> 
<dt>ste(4)</dt> 
<dd>Sundance ST201 (D-Link DFE-550TX)</dd> 
<dt>stge(4)</dt> 
<dd>Sundance/Tamarack TC9021 Gigabit Ethernet</dd> 
<dt>tl(4)</dt> 
<dd>Texas Instruments ThunderLAN</dd> 
<dt>tx(4)</dt> 
<dd>SMC EtherPower II (83c170)</dd> 
<dt>udav(4)</dt> 
<dd>Davicom DM9601 USB Ethernet</dd> 
<dt>ure(4)</dt> 
<dd>RealTek RTL8152 USB To Fast Ethernet</dd> 
<dt>vge(4)</dt> 
<dd>VIA VT612x PCI Gigabit Ethernet</dd> 
<dt>vr(4)</dt> 
<dd>VIA Rhine, Rhine II</dd> 
<dt>vte(4)</dt> 
<dd>DM&amp;P Vortex86 RDC R6040 Fast Ethernet</dd> 
<dt>wb(4)</dt> 
<dd>Winbond W89C840F</dd> 
<dt>xl(4)</dt> 
<dd>3Com 3c90x</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>The implementation of <code>miibus</code> was originally intended to have similar API interfaces to BSD/OS 3.0 and NetBSD, but as a result are not well behaved newbus device drivers.</p> <h2>SEE ALSO</h2>
<p>ae(4), age(4), alc(4), ale(4), arp(4), aue(4), axe(4), axge(4), bce(4), bfe(4), bge(4), cas(4), dc(4), ed(4), et(4), fxp(4), gem(4), hme(4), jme(4), lge(4), msk(4), netintro(4), nfe(4), nge(4), pcn(4), re(4), rgephy(4), rl(4), rue(4), sf(4), sge(4), <a href="/docs/linux/man/4-sis/">sis</a>(4), sk(4), smsc(4), ste(4), stge(4), tl(4), tx(4), udav(4), ure(4), vge(4), vr(4), vte(4), wb(4), xl(4)</p> <h2>STANDARDS</h2>
<p>More information on MII can be found in the IEEE 802.3 Standard.</p> <h2>HISTORY</h2>
<p>The <code>miibus</code> driver first appeared in FreeBSD 3.3.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p>
