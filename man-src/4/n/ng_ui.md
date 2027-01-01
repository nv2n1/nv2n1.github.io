---
title: "ng_UI(4)"
name: "ng_ui"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ui/"
description: "ng_UI – UI netgraph node type"
---

<p><code>ng_UI</code> – UI netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_UI.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>UI</code> node type has two hooks, <code>upstream</code> and <code>downstream</code>. Packets received on <code>downstream</code> must have 0x03 (indicating unnumbered information) as their first byte; if not the packet is dropped. This byte is then stripped and the remainder of the packet sent out on <code>upstream</code>.</p>
<p>Conversely, packets received on <code>upstream</code> will have a 0x03 byte prepended to them before being forwarded out on the <code>downstream</code> hook.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>downstream</var></dt> 
<dd>Downstream connection. Packets on this side of the node have a 0x03 as their first byte.</dd> 
<dt><var>upstream</var></dt> 
<dd>Upstream connection. Packets on this side of the node have the initial 0x03 byte stripped off.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when both hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_UI</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
