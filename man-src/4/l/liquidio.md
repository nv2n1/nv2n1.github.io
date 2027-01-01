---
title: "liquidio(4)"
name: "liquidio"
section: "4"
letter: "l"
url: "/docs/linux/man/4-liquidio/"
description: "liquidio – Cavium 10Gb/25Gb Ethernet driver for the FreeBSD operating system"
---

<p><code>liquidio</code> – Cavium 10Gb/25Gb Ethernet driver for the FreeBSD operating system</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device lio</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_lio_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>liquidio</code> driver provides support for 23XX 10Gb/25Gb Ethernet adapters. The driver supports Jumbo Frames, Transmit/Receive checksum offload, TCP segmentation offload (TSO), Large Receive Offload (LRO), VLAN tag insertion/extraction, VLAN checksum offload, VLAN TSO, and Receive Side Steering (RSS)</p>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames. The maximum MTU size for Jumbo Frames is 16000.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>liquidio</code> driver supports the following cards:</p>

<ul> <li>LiquidIO II CN2350 210SV/225SV</li> <li>LiquidIO II CN2360 210SV/225SV</li>
</ul> <h2>LOADER TUBABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.lio.fw_type</var></dt> 
<dd> <p>String that specifies type of firmware to be loaded. Default is &quot;nic&quot;. Use &quot;none&quot; to load firmware from flash.</p> </dd> 
<dt><var>hw.lio.num_queues_per_pf0</var></dt> 
<dd> <p>Unsigned integers that specify number of queues per PF0. Valid range is 0 to 64. Use 0 to derive autoconfigures based on the number of cpus with a max of 8</p> </dd> 
<dt><var>hw.lio.num_queues_per_pf1</var></dt> 
<dd> <p>Unsigned integers that specify number of queues per PF1. Valid range is 0 to 64. Use 0 to derive autoconfigures based on the number of cpus with a max of 8</p> </dd> 
<dt><var>hw.lio.console_bitmask</var></dt> 
<dd> <p>Bitmask indicating which consoles have debug output redirected to syslog.</p> </dd> 
<dt><var>hw.lio.rss</var></dt> 
<dd> <p>To enable/disable driver RSS support</p> </dd> 
<dt><var>hw.lio.hwlro</var></dt> 
<dd> <p>To enable/disable hardware LRO</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Cavium support website at: http://support.cavium.com.</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>liquidio</code> device driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>liquidio</code> driver was written by Derek Chickles &lt;<a href="mailto:derek.chickles@cavium.com">derek.chickles@cavium.com</a>&gt;.</p>
