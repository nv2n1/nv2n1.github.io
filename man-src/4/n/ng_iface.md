---
title: "ng_iface(4)"
name: "ng_iface"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_iface/"
description: "ng_iface – interface netgraph node type"
---

<p><code>ng_iface</code> – interface netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_iface.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>An <code>iface</code> node is both a netgraph node and a system networking interface. When an <code>iface</code> node is created, a new interface appears which is accessible via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). <code>Iface</code> node interfaces are named <code>ng0</code>, <code>ng1</code>, etc. When a node is shutdown, the corresponding interface is removed and the interface name becomes available for reuse by future <code>iface</code> nodes; new nodes always take the first unused interface. The node itself is assigned the same name as its interface, unless the name already exists, in which case the node remains unnamed.</p>
<p>An <code>iface</code> node has a single hook corresponding to each supported protocol. Packets transmitted via the interface flow out the corresponding protocol-specific hook. Similarly, packets received on a hook appear on the interface as packets received into the corresponding protocol stack. The currently supported protocols are IP and IPv6.</p>
<p>An <code>iface</code> node can be configured as a point-to-point interface or a broadcast interface. The configuration can only be changed when the interface is down. The default mode is point-to-point.</p>
<p><code>Iface</code> nodes support the Berkeley Packet Filter (BPF).</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>inet</var></dt> 
<dd>Transmission and reception of IP packets.</dd> 
<dt><var>inet6</var></dt> 
<dd>Transmission and reception of IPv6 packets.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_IFACE_GET_IFNAME</code> (<code>getifname</code>)</dt> 
<dd>Returns the name of the associated interface as a <code>NUL</code>-terminated ASCII string. Normally this is the same as the name of the node.</dd> 
<dt><code>NGM_IFACE_GET_IFINDEX</code> (<code>getifindex</code>)</dt> 
<dd>Returns the global index of the associated interface as a 32 bit integer.</dd> 
<dt><code>NGM_IFACE_POINT2POINT</code> (<code>point2point</code>)</dt> 
<dd>Set the interface to point-to-point mode. The interface must not currently be up.</dd> 
<dt><code>NGM_IFACE_BROADCAST</code> (<code>broadcast</code>)</dt> 
<dd>Set the interface to broadcast mode. The interface must not currently be up.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message. The associated interface is removed and becomes available for use by future <code>iface</code> nodes.</p>
<p>Unlike most other node types, an <code>iface</code> node does <i>not</i> go away when all hooks have been disconnected; rather, and explicit <code>NGM_SHUTDOWN</code> control message is required.</p> <h2>ALTQ Support</h2>
<p>The <code>ng_iface</code> interface supports ALTQ bandwidth management feature. However, <code>ng_iface</code> is a special case, since it is not a physical interface with limited bandwidth. One should not turn ALTQ on <code>ng_iface</code> if the latter corresponds to some tunneled connection, e.g. PPPoE or PPTP. In this case, ALTQ should be configured on the interface that is used to transmit the encapsulated packets. In case when your graph ends up with some kind of serial line, either synchronous or modem, the <code>ng_iface</code> is the right place to turn ALTQ on.</p> <h2>Nesting</h2>
<p><code>ng_iface</code> supports nesting, a configuration when traffic of one <code>ng_iface</code> interface flows through the other. The default maximum allowed nesting level is 2. It can be changed at runtime setting <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.graph.iface.max_nesting</var> to the desired level of nesting.</p> <h2>SEE ALSO</h2>
<p>altq(4), bpf(4), netgraph(4), ng_cisco(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8) sysctl</p> <h2>HISTORY</h2>
<p>The <code>iface</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p>
