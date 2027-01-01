---
title: "if_gem(4)"
name: "if_gem"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_gem/"
description: "gem – ERI/GEM/GMAC Ethernet device driver"
---

<p><code>gem</code> – ERI/GEM/GMAC Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device gem</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_gem_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>gem</code> driver provides support for the GMAC Ethernet hardware found mostly in the last Apple PowerBooks G3s and most G4-based Apple hardware, as well as Sun UltraSPARC machines.</p>
<p>All controllers supported by the <code>gem</code> driver have TCP checksum offload capability for both receive and transmit, support for the reception and transmission of extended frames for vlan(4) and a 512-bit multicast hash filter.</p> <h2>HARDWARE</h2>
<p>Chips supported by the <code>gem</code> driver include:</p>

<ul> <li>Apple GMAC</li> <li>Sun ERI 10/100 Mbps Ethernet</li> <li>Sun GEM Gigabit Ethernet</li>
</ul>
<p>The following add-on cards are known to work with the <code>gem</code> driver at this time:</p>

<ul> <li>Sun Gigabit Ethernet PCI 2.0/3.0 (GBE/P) (part no. 501-4373)</li> <li>Sun Gigabit Ethernet SBus 2.0/3.0 (GBE/S) (part no. 501-4375)</li>
</ul> <h2>NOTES</h2>
<p>On sparc64 the <code>gem</code> driver respects the <var>local-mac-address?</var> system configuration variable which can be set in the Open Firmware boot monitor using the <code>setenv</code> command or by eeprom(8). If set to “<code>false</code>” (the default), the <code>gem</code> driver will use the system's default MAC address for all of its devices. If set to “<code>true</code>”, the unique MAC address of each interface is used if present rather than the system's default MAC address.</p>
<p>Supported interfaces having their own MAC address include the on-board Sun ERI 10/100 Mbps on boards equipped with more than one Ethernet interface and the Sun Gigabit Ethernet 2.0/3.0 GBE add-on cards.</p> <h2>SEE ALSO</h2>
<p>altq(4), miibus(4), netintro(4), vlan(4), eeprom(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>gem</code> device driver appeared in NetBSD 1.6. The first FreeBSD version to include it was FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>gem</code> driver was written for NetBSD by Eduardo Horvath &lt;<a href="mailto:eeh@NetBSD.org">eeh@NetBSD.org</a>&gt;. It was ported to FreeBSD by Thomas Moestl &lt;<a href="mailto:tmm@FreeBSD.org">tmm@FreeBSD.org</a>&gt; and later on improved by Marius Strobl &lt;<a href="mailto:marius@FreeBSD.org">marius@FreeBSD.org</a>&gt;. The man page was written by Thomas Klausner &lt;<a href="mailto:wiz@NetBSD.org">wiz@NetBSD.org</a>&gt;.</p>
