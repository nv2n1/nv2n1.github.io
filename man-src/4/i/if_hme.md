---
title: "if_hme(4)"
name: "if_hme"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_hme/"
description: "hme – Sun Microelectronics STP2002-STQ Ethernet interfaces device driver"
---

<p><code>hme</code> – Sun Microelectronics STP2002-STQ Ethernet interfaces device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device hme</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_hme_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>hme</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>hme</code> driver supports Sun Microelectronics STP2002-STQ “Happy Meal Ethernet” Fast Ethernet interfaces.</p>
<p>All controllers supported by the <code>hme</code> driver have TCP checksum offload capability for both receive and transmit, support for the reception and transmission of extended frames for vlan(4) and a 128-bit multicast hash filter.</p> <h2>HARDWARE</h2>
<p>The <code>hme</code> driver supports the on-board Ethernet interfaces of many Sun UltraSPARC workstation and server models.</p>
<p>Cards supported by the <code>hme</code> driver include:</p>

<ul> <li>Sun PCI SunSwift Adapter (“SUNW,hme”)</li> <li>Sun SBus SunSwift Adapter (“hme” and “SUNW,hme”)</li> <li>Sun PCI Sun100BaseT Adapter 2.0 (“SUNW,hme”)</li> <li>Sun SBus Sun100BaseT 2.0 (“SUNW,hme”)</li> <li>Sun PCI Quad FastEthernet Controller (“SUNW,qfe”)</li> <li>Sun SBus Quad FastEthernet Controller (“SUNW,qfe”)</li>
</ul> <h2>NOTES</h2>
<p>On sparc64 the <code>hme</code> driver respects the <var>local-mac-address?</var> system configuration variable which can be set in the Open Firmware boot monitor using the <code>setenv</code> command or by eeprom(8). If set to “<code>false</code>” (the default), the <code>hme</code> driver will use the system's default MAC address for all of its devices. If set to “<code>true</code>”, the unique MAC address of each interface is used if present rather than the system's default MAC address.</p>
<p>Supported interfaces having their own MAC address include on-board versions on boards equipped with more than one Ethernet interface and all add-on cards except the single-port SBus versions.</p> <h2>SEE ALSO</h2>
<p>altq(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), miibus(4), netintro(4), vlan(4), eeprom(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>Sun Microelectronics, STP2002QFP Fast Ethernet, Parallel Port, SCSI (FEPS) User's Guide, <a href="http://mediacast.sun.com/users/Barton808/media/STP2002QFP-FEPs_UG.pdf">http://mediacast.sun.com/users/Barton808/media/STP2002QFP-FEPs_UG.pdf</a>, April 1996.</cite></p> <h2>HISTORY</h2>
<p>The <code>hme</code> driver first appeared in NetBSD 1.5. The first FreeBSD version to include it was FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>hme</code> driver was written by Paul Kranenburg &lt;<a href="mailto:pk@NetBSD.org">pk@NetBSD.org</a>&gt;.</p>
