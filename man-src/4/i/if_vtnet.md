---
title: "if_vtnet(4)"
name: "if_vtnet"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vtnet/"
description: "vtnet – VirtIO Ethernet driver"
---

<p><code>vtnet</code> – VirtIO Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device vtnet</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_vtnet_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vtnet</code> device driver provides support for VirtIO Ethernet devices.</p>
<p>If the hypervisor advertises the appropriate features, the <code>vtnet</code> driver supports TCP/UDP checksum offload for both transmit and receive, TCP segmentation offload (TSO), TCP large receive offload (LRO), hardware VLAN tag stripping/insertion features, a multicast hash filter, as well as Jumbo Frames (up to 9216 bytes), which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vtnet.csum_disable</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtnet.</var><var>X</var><var>.csum_disable</var></dt> 
<dd>This tunable disables receive and send checksum offload. The default value is 0.</dd> 
<dt><var>hw.vtnet.tso_disable</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtnet.</var><var>X</var><var>.tso_disable</var></dt> 
<dd>This tunable disables TSO. The default value is 0.</dd> 
<dt><var>hw.vtnet.lro_disable</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtnet.</var><var>X</var><var>.lro_disable</var></dt> 
<dd>This tunable disables LRO. The default value is 0.</dd> 
<dt><var>hw.vtnet.mq_disable</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtnet.</var><var>X</var><var>.mq_disable</var></dt> 
<dd>This tunable disables multiqueue. The default value is 0.</dd> 
<dt><var>hw.vtnet.mq_max_pairs</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.vtnet.</var><var>X</var><var>.mq_max_pairs</var></dt> 
<dd>This tunable sets the maximum number of transmit and receive queue pairs. Multiple queues are only supported when the Multiqueue feature is negotiated. This driver supports a maximum of 8 queue pairs. The number of queue pairs used is the lesser of the maximum supported by the driver and the hypervisor, the number of CPUs present in the guest, and this tunable if not zero. The default value is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), virtio(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>vtnet</code> driver was written by Bryan Venteicher &lt;<a href="mailto:bryanv@FreeBSD.org">bryanv@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 9.0.</p> <h2>CAVEATS</h2>
<p>The <code>vtnet</code> driver only supports LRO when the hypervisor advertises the mergeable buffer feature.</p>
