---
title: "ng_eiface(4)"
name: "ng_eiface"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_eiface/"
description: "ng_eiface – generic Ethernet interface netgraph node type"
---

<p><code>ng_eiface</code> – generic Ethernet interface netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_eiface.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <var>eiface</var> netgraph node implements the generic Ethernet interface. When an <var>eiface</var> node is created, a new interface appears which is accessible via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). These interfaces are named “<code>ngeth0</code>”, “<code>ngeth1</code>”, etc. When a node is shut down, the corresponding interface is removed, and the interface name becomes available for reuse by future <var>eiface</var> nodes. New nodes always take the first unused interface.</p> <h2>HOOKS</h2>
<p>An <var>eiface</var> node has a single hook named <var>ether</var>, which should be connected to the Ethernet downstream, for example, to the ng_vlan(4) node. Packets transmitted via the interface flow out this hook. Similarly, packets received on the hook go to the protocol stack as packets received by any real Ethernet interface.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_EIFACE_SET</code> (<code>set</code>)</dt> 
<dd>Set link-level address of the interface. Requires <var>struct ether_addr</var> as an argument. This message also has an ASCII version, called “<code>set</code>”, which requires as an argument an ASCII string consisting of 6 colon-separated hex digits.</dd> 
<dt><code>NGM_EIFACE_GET_IFNAME</code> (<code>getifname</code>)</dt> 
<dd>Return the name of the associated interface as a <code>NULL</code>-terminated ASCII string.</dd> 
<dt><code>NGM_EIFACE_GET_IFADDRS</code></dt> 
<dd>Return the list of link-level addresses associated with the node.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message. The associated interface is removed and its name becomes available for reuse by future <var>eiface</var> nodes.</p>
<p>Unlike most other node types, an <var>eiface</var> node does <i>not</i> go away when all hooks have been disconnected; rather, an explicit <code>NGM_SHUTDOWN</code> control message is required.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ether(4), ng_iface(4), ng_vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <var>eiface</var> node type was implemented in FreeBSD 4.6.</p> <h2>AUTHORS</h2>
<p>The <var>eiface</var> node type was written by Vitaly V Belekhov. This manual page was written by Gleb Smirnoff.</p>
