---
title: "if_cas(4)"
name: "if_cas"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_cas/"
description: "cas – Sun Cassini/Cassini+ and National Semiconductor DP83065 Saturn Gigabit Ethernet driver"
---

<p><code>cas</code> – Sun Cassini/Cassini+ and National Semiconductor DP83065 Saturn Gigabit Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device cas</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cas_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cas</code> driver provides support for the Sun Cassini/Cassini+ and National Semiconductor DP83065 Saturn Gigabit Ethernet controllers found on-board in Sun UltraSPARC machines and as add-on cards.</p>
<p>All controllers supported by the <code>cas</code> driver have TCP/UDP checksum offload capability for both receive and transmit, support for the reception and transmission of extended frames for vlan(4) and an interrupt coalescing/moderation mechanism as well as a 512-bit multicast hash filter.</p>
<p>The <code>cas</code> driver also supports Jumbo Frames (up to 9022 bytes), which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p> <h2>HARDWARE</h2>
<p>The chips supported by the <code>cas</code> driver are:</p>

<ul> <li>National Semiconductor DP83065 Saturn Gigabit Ethernet</li> <li>Sun Cassini Gigabit Ethernet</li> <li>Sun Cassini+ Gigabit Ethernet</li>
</ul>
<p>The following add-on cards are known to work with the <code>cas</code> driver at this time:</p>

<ul> <li>Sun GigaSwift Ethernet 1.0 MMF (Cassini Kuheen) (part no. 501-5524)</li> <li>Sun GigaSwift Ethernet 1.0 UTP (Cassini) (part no. 501-5902)</li> <li>Sun GigaSwift Ethernet UTP (GCS) (part no. 501-6719)</li> <li>Sun Quad GigaSwift Ethernet UTP (QGE) (part no. 501-6522)</li> <li>Sun Quad GigaSwift Ethernet PCI-X (QGE-X) (part no. 501-6738)</li>
</ul> <h2>NOTES</h2>
<p>On sparc64 the <code>cas</code> driver respects the <var>local-mac-address?</var> system configuration variable which can be set in the Open Firmware boot monitor using the <code>setenv</code> command or by eeprom(8). If set to “<code>false</code>” (the default), the <code>cas</code> driver will use the system's default MAC address for all of its devices. If set to “<code>true</code>”, the unique MAC address of each interface is used if present rather than the system's default MAC address.</p>
<p>Supported interfaces having their own MAC address include on-board versions on boards equipped with more than one Ethernet interface and all add-on cards.</p> <h2>SEE ALSO</h2>
<p>altq(4), miibus(4), netintro(4), vlan(4), eeprom(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>cas</code> device driver appeared in FreeBSD 8.0 and FreeBSD 7.3. It is named after the <code>cas</code> driver which first appeared in OpenBSD 4.1 and supports the same set of controllers but is otherwise unrelated.</p> <h2>AUTHORS</h2>
<p>The <code>cas</code> driver was written by Marius Strobl &lt;<a href="mailto:marius@FreeBSD.org">marius@FreeBSD.org</a>&gt; based on the gem(4) driver.</p>
