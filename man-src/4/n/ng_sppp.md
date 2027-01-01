---
title: "ng_sppp(4)"
name: "ng_sppp"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_sppp/"
description: "ng_sppp – sppp netgraph node type"
---

<p><code>ng_sppp</code> – sppp netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_sppp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>An <code>sppp</code> node is a netgraph(4) interface to the original sppp(4) network module for synchronous lines. Currently, sppp(4) supports PPP and Cisco HDLC protocols. An <code>sppp</code> node could be considered as an alternative kernel mode PPP implementation to net/mpd port + ng_ppp(4), and as an alternative to ng_cisco(4) node. While having less features than net/mpd + ng_ppp(4), it is significantly easier to use in the majority of simple configurations, and allows the administrator to not install the net/mpd port. With <code>sppp</code> you do not need any other nodes, not even an ng_iface(4) node. When an <code>sppp</code> node is created, a new interface appears which is accessible via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). Network interfaces corresponding to <code>sppp</code> nodes are named <code>sppp0</code>, <code>sppp1</code>, etc. When a node is shut down, the corresponding interface is removed, and the interface name becomes available for reuse by future <code>sppp</code> nodes. New nodes always take the first unused interface. The node itself is assigned the same name as its interface, unless the name already exists, in which case the node remains unnamed. The <code>sppp</code> node allows drivers written to the old sppp(4) interface to be rewritten using the newer more powerful netgraph(4) interface, and still behave in a compatible manner without supporting both network modules.</p>
<p>An <code>sppp</code> node has a single hook named <var>downstream</var>. Usually it is connected directly to a device driver hook.</p>
<p>The <code>sppp</code> nodes support the Berkeley Packet Filter, bpf(4).</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>downstream</var></dt> 
<dd>The connection to the synchronous line.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_SPPP_GET_IFNAME</code> (<code>getifname</code>)</dt> 
<dd>Returns the name of the associated interface as a <code>NUL</code>-terminated ASCII string. Normally this is the same as the name of the node.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message. The associated interface is removed and becomes available for use by future <code>sppp</code> nodes.</p>
<p>Unlike most other node types and like ng_iface(4) does, an <code>sppp</code> node does <i>not</i> go away when all hooks have been disconnected; rather, an explicit <code>NGM_SHUTDOWN</code> control message is required.</p> <h2>EXAMPLES</h2>
<p>For example, if you have the cx(4) device, you could run PPP over it with just one command:</p>

<p><code>ngctl mkpeer cx0: sppp rawdata downstream</code></p>
<p>Now you have the <code>sppp0</code> interface (if this was the first <code>sppp</code> node) which can be accessed via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) as a normal network interface, or via spppcontrol(8) as an sppp(4) interface.</p> <h2>SEE ALSO</h2>
<p>bpf(4), cx(4), netgraph(4), ng_cisco(4), ng_iface(4), ng_ppp(4), sppp(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8), spppcontrol(8)</p>
<p>For complex networking topologies you may want to look at net/mpd port.</p> <h2>HISTORY</h2>
<p>The <code>sppp</code> node type was implemented for FreeBSD 5.0. It was included to the system since FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>Copyright (C) 2003-2004 Roman Kurakin &lt;<a href="mailto:rik@cronyx.ru">rik@cronyx.ru</a>&gt;</p>
