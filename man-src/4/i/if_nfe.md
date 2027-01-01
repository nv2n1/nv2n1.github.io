---
title: "if_nfe(4)"
name: "if_nfe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_nfe/"
description: "nfe – NVIDIA nForce MCP Ethernet driver"
---

<p><code>nfe</code> – NVIDIA nForce MCP Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device nfe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_nfe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nfe</code> driver supports PCI Ethernet adapters based on the NVIDIA nForce Media and Communications Processors (MCP), such as the nForce, nForce 2, nForce 3, CK804, MCP04, MCP51, MCP55, MCP61, MCP65, MCP67, MCP73, MCP77 and MCP79 Ethernet controller chips.</p>
<p>Supported features include (hardware support provided):</p>

<ul> <li>Receive/Transmit IP/TCP/UDP checksum offload</li> <li>Hardware VLAN tag insertion/stripping</li> <li>TCP segmentation offload (TSO)</li> <li>MSI/MSI-X</li> <li>Jumbo Frames</li>
</ul>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p>
<p>The <code>nfe</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd> 
<dt><code>1000baseT</code></dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation (recent models only).</dd>
</dl>
<p>The <code>nfe</code> driver supports the following media options:</p>
<dl> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>nfe</code> driver supports the following NVIDIA MCP onboard adapters:</p>

<ul> <li>NVIDIA nForce MCP Networking Adapter</li> <li>NVIDIA nForce MCP04 Networking Adapter</li> <li>NVIDIA nForce 430 MCP12 Networking Adapter</li> <li>NVIDIA nForce 430 MCP13 Networking Adapter</li> <li>NVIDIA nForce MCP51 Networking Adapter</li> <li>NVIDIA nForce MCP55 Networking Adapter</li> <li>NVIDIA nForce MCP61 Networking Adapter</li> <li>NVIDIA nForce MCP65 Networking Adapter</li> <li>NVIDIA nForce MCP67 Networking Adapter</li> <li>NVIDIA nForce MCP73 Networking Adapter</li> <li>NVIDIA nForce MCP77 Networking Adapter</li> <li>NVIDIA nForce MCP79 Networking Adapter</li> <li>NVIDIA nForce2 MCP2 Networking Adapter</li> <li>NVIDIA nForce2 400 MCP4 Networking Adapter</li> <li>NVIDIA nForce2 400 MCP5 Networking Adapter</li> <li>NVIDIA nForce3 MCP3 Networking Adapter</li> <li>NVIDIA nForce3 250 MCP6 Networking Adapter</li> <li>NVIDIA nForce3 MCP7 Networking Adapter</li> <li>NVIDIA nForce4 CK804 MCP8 Networking Adapter</li> <li>NVIDIA nForce4 CK804 MCP9 Networking Adapter</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.nfe.msi_disable</var></dt> 
<dd>Whether or not MSI support is enabled in the driver. The default value is 0.</dd> 
<dt><var>hw.nfe.msix_disable</var></dt> 
<dd>Whether or not MSI-X support is enabled in the driver. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables can be used to modify or monitor <code>nfe</code> behavior.</p>
<dl> 
<dt><var>dev.nfe.%d.process_limit</var></dt> 
<dd>Maximum number of Rx events to be processed in the event loop before rescheduling a taskqueue. The accepted range is 50 to 255, the default value is 192. The interface does not need to be brought down and up again before a change takes effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), miibus(4), netintro(4), pci(4), polling(4), rgephy(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>nfe</code> device driver first appeared in OpenBSD 3.9, and then in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>nfe</code> driver was written by Jonathan Gray &lt;<a href="mailto:jsg@openbsd.org">jsg@openbsd.org</a>&gt; and Damien Bergamini &lt;<a href="mailto:damien@openbsd.org">damien@openbsd.org</a>&gt;. The <code>nfe</code> driver was ported to FreeBSD by Shigeaki Tagashira &lt;<a href="mailto:shigeaki@se.hiroshima-u.ac.jp">shigeaki@se.hiroshima-u.ac.jp</a>&gt;.</p>
