---
title: "if_ixgbe(4)"
name: "if_ixgbe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ixgbe/"
description: "ixgbe – Intel(R) 10Gb Ethernet driver for the FreeBSD operating system"
---

<p><code>ixgbe</code> – Intel(R) 10Gb Ethernet driver for the FreeBSD operating system</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iflib device ixgbe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ixgbe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ixgbe</code> driver provides support for PCI 10Gb Ethernet adapters based on the Intel 82598EB Intel(R) Network Connections. The driver supports Jumbo Frames, MSIX, TSO, and RSS.</p>
<p>For questions related to hardware requirements, refer to the documentation supplied with your Intel 10GbE adapter. All hardware requirements listed apply to use with FreeBSD.</p>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames. The maximum MTU size for Jumbo Frames is 16114.</p>
<p>This driver version supports VLANs. For information on enabling VLANs, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>ixgbe</code> driver supports the following cards:</p>

<ul> <li>Intel(R) 10 Gigabit XF SR/AF Dual Port Server Adapter</li> <li>Intel(R) 10 Gigabit XF SR/LR Server Adapter</li> <li>Intel(R) 82598EB 10 Gigabit AF Network Connection</li> <li>Intel(R) 82598EB 10 Gigabit AT CX4 Network Connection</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ixgbe%d: Unable to allocate bus resource: memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>ixgbe%d: Unable to allocate bus resource: interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>ixgbe%d: watchdog timeout -- resetting</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Intel support website at: http://support.intel.com.</p>
<p>If an issue is identified with the released source code on the supported kernel with a supported adapter, email the specific information related to the issue to &lt;<a href="mailto:freebsd@intel.com">freebsd@intel.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ixgbe</code> device driver first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>ixgbe</code> driver was written by Intel Corporation &lt;<a href="mailto:freebsd@intel.com">freebsd@intel.com</a>&gt;.</p>
