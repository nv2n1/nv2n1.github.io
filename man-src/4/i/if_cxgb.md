---
title: "if_cxgb(4)"
name: "if_cxgb"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_cxgb/"
description: "cxgb – Chelsio T3 10 Gigabit Ethernet adapter driver"
---

<p><code>cxgb</code> – Chelsio T3 10 Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device firmware device cxgb</p><p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cxgb_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cxgb</code> driver supports Transmit/Receive checksum offload, Jumbo Frames, TCP segmentation offload (TSO), Large Receive Offload (LRO), VLAN hardware insertion / extraction, and VLAN checksum offload. For further hardware information, see http://www.chelsio.com/.</p>
<p>For questions related to hardware requirements, refer to the documentation supplied with your Chelsio T3 adapter. All hardware requirements listed apply to use with FreeBSD.</p>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames. The maximum MTU size for Jumbo Frames is 9000.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>cxgb</code> driver supports 10 Gigabit and 1 Gigabit Ethernet adapters based on the T3 and T3B chipset:</p>

<ul> <li>Chelsio 10GBase-CX4</li> <li>Chelsio 10GBase-LR</li> <li>Chelsio 10GBase-SR</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>cxgb%d: Unable to allocate bus resource: memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>cxgb%d: Unable to allocate bus resource: interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>cxgb%d: Could not find firmware image %s</dt> 
<dd>The appropriate firmware kld module was not installed. This is a fatal initialization error.</dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Chelsio support website at: http://www.chelsio.com/.</p>
<p>If an issue is identified with the released source code on the supported kernel with a supported adapter, email the specific information related to the issue to &lt;<a href="mailto:support@chelsio.com">support@chelsio.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>cxgb</code> device driver first appeared in FreeBSD 6.3 and FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>cxgb</code> driver was written by Kip Macy &lt;<a href="mailto:kmacy@FreeBSD.org">kmacy@FreeBSD.org</a>&gt; with substantial support from Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;.</p>
