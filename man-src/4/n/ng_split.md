---
title: "ng_split(4)"
name: "ng_split"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_split/"
description: "ng_split – netgraph node to separate incoming and outgoing flows"
---

<p><code>ng_split</code> – netgraph node to separate incoming and outgoing flows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_split.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>split</code> node type is used to split a bidirectional stream of packets into two separate unidirectional streams of packets.</p> <h2>HOOKS</h2>
<p>This node type supports the following three hooks:</p>
<dl> 
<dt><var>in</var></dt> 
<dd>Packets received on <i>in</i> are forwarded to <i>mixed</i>.</dd> 
<dt><var>out</var></dt> 
<dd>Packets received on <i>out</i> will be discarded as illegal.</dd> 
<dt><var>mixed</var></dt> 
<dd>Packets received on <i>mixed</i> are forwarded to <i>out</i>.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_split</code> node type was implemented in FreeBSD 3.5 but incorporated into FreeBSD in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt; <br/> Vitaly V. Belekhov &lt;<a href="mailto:vitaly@riss-telecom.ru">vitaly@riss-telecom.ru</a>&gt;</p>
