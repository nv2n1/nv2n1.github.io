---
title: "if_iavf(4)"
name: "if_iavf"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_iavf/"
description: "iavf – Intel Adaptive Virtual Function driver"
---

<p><code>iavf</code> – Intel Adaptive Virtual Function driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iflib device iavf</p><p>To load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_iavf_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iavf</code> driver provides support for the PCI Virtual Functions from the 700 Series of ethernet devices and newer product families. The driver supports Jumbo Frames, TX/RX checksum offload, TCP segmentation offload (TSO), Large Receive Offload (LRO), VLAN tag insertion/extraction, VLAN checksum offload, VLAN TSO, and Receive Side Steering (RSS), all for both IPv4 and IPv6. For further hardware information and questions related to hardware requirements, see http://support.intel.com/.</p>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames. The maximum MTU size for Jumbo Frames is 9706.</p>
<p>Offloads are also controlled via the interface, for instance, checksumming for both IPv4 and IPv6 can be set and unset, TSO4 and/or TSO6, and finally LRO can be set and unset.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p><i>NOTE</i>: This <code>iavf</code> driver is only for Virtual Functions. For 700 series Physical Functions, use the ixl(4) driver.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.iavf.rx_itr</var></dt> 
<dd>The RX interrupt rate value, set to 62 (124 usec) by default.</dd> 
<dt><var>hw.iavf.tx_itr</var></dt> 
<dd>The TX interrupt rate value, set to 122 (244 usec) by default.</dd> 
<dt><var>hw.iavf.enable_head_writeback</var></dt> 
<dd>When the driver is finding the last TX descriptor processed by the hardware, use a value written to memory by the hardware instead of scanning the descriptor ring for completed descriptors. Disabled by default; this mimics the &quot;legacy&quot; TX behavior found in ixgbe(4). to ensure compatibility with future, non-700 series VF devices.</dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Intel support website at: http://support.intel.com/.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to <a href="mailto:freebsd@intel.com">freebsd@intel.com</a>.</p> <h2>SEE ALSO</h2>
<p>arp(4), ixl(4), netintro(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), iflib(9)</p> <h2>HISTORY</h2>
<p>The <code>iavf</code> device driver first appeared in FreeBSD 10.1. under the name &quot;ixlv&quot; It was converted to use iflib(9) and changed to its current name in FreeBSD 12.</p> <h2>AUTHORS</h2>
<p>The <code>iavf</code> driver was written by Jack Vogel &lt;<a href="mailto:jfv@freebsd.org">jfv@freebsd.org</a>&gt; and Eric Joyner &lt;<a href="mailto:erj@freebsd.org">erj@freebsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>This driver is supposed to function on VFs spawned from future network devices by Intel, but at the time of this writing, has only been tested on the 700 series VFs.</p>
