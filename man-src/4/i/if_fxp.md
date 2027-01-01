---
title: "if_fxp(4)"
name: "if_fxp"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_fxp/"
description: "fxp – Intel EtherExpress PRO/100 Ethernet device driver"
---

<p><code>fxp</code> – Intel EtherExpress PRO/100 Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device fxp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_fxp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fxp</code> driver provides support for Ethernet adapters based on the Intel i82557, i82558, i82559, i82550, and i82562 chips. The driver supports TCP/UDP/IP checksum offload for both transmit and receive on i82550 and i82551. On i82559 only TCP/UDP checksum offload for receive is supported. TCP segmentation offload (TSO) for IPv4 as well as VLAN hardware tag insertion/stripping is supported on i82550 and i82551. Wake On Lan (WOL) support is provided on all controllers except i82557, i82259ER and early i82558 revisions.</p>
<p>The <code>fxp</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The autoselected mode can be overridden by adding the media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd>
</dl>
<p>The <code>fxp</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>Note that 100baseTX media type is not available on the Pro/10. For further information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>The <code>fxp</code> driver supports reception and transmission of extended frames for vlan(4). This capability of <code>fxp</code> can be controlled by means of the <code>vlanmtu</code> parameter to <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>The <code>fxp</code> driver also supports a special link option:</p>
<dl> 
<dt><code>link0</code></dt> 
<dd>Some chip revisions have loadable microcode which can be used to reduce the interrupt load on the host cpu. Not all boards have microcode support. Setting the <code>link0</code> flag with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) will download the microcode to the chip if it is available.</dd>
</dl> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>fxp</code> driver include:</p>

<ul> <li>Intel EtherExpress PRO/10</li> <li>Intel InBusiness 10/100</li> <li>Intel PRO/100B / EtherExpressPRO/100 B PCI Adapter</li> <li>Intel PRO/100+ Management Adapter</li> <li>Intel PRO/100 VE Desktop Adapter</li> <li>Intel PRO/100 VM Network Connection</li> <li>Intel PRO/100 M Desktop Adapter</li> <li>Intel PRO/100 S Desktop, Server and Dual-Port Server Adapters</li> <li>Many on-board network interfaces on Intel motherboards</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5). The following variables are available as both loader(8) tunables and <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables:</p>
<dl> 
<dt><var>dev.fxp.%d.int_delay</var></dt> 
<dd>Maximum amount of time, in microseconds, that an interrupt may be delayed in an attempt to coalesce interrupts. This is only effective if the Intel microcode is loaded. The accepted range is 300 to 3000, the default is 1000.</dd> 
<dt><var>dev.fxp.%d.bundle_max</var></dt> 
<dd>Number of packets that will be bundled, before an interrupt is generated. This is only effective if the Intel microcode is loaded. The accepted range is 1 to 65535, the default is 6.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables.</p>
<dl> 
<dt><var>dev.fxp.%d.rnr</var></dt> 
<dd>This is a read-only variable and shows the number of events of RNR (resource not ready).</dd> 
<dt><var>dev.fxp.%d.stats</var></dt> 
<dd>This is a read-only variable and displays useful MAC counters maintained in the driver.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>fxp%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>fxp%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>fxp%d: Failed to malloc memory</dt> 
<dd>There are not enough mbuf's available for allocation.</dd> 
<dt>fxp%d: device timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>fxp%d: Microcode loaded, int_delay: %d usec bundle_max: %d</dt> 
<dd>The chip has successfully downloaded the microcode, and changed the parameterized values to the given settings.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>fxp</code> device driver first appeared in FreeBSD 2.1.</p> <h2>AUTHORS</h2>
<p>The <code>fxp</code> device driver was written by David Greenman. It has then been updated to use the busdma API and made endian-clean by Maxime Henrion. This manual page was written by David E. O'Brien.</p>
