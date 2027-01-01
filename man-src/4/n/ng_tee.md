---
title: "ng_tee(4)"
name: "ng_tee"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_tee/"
description: "ng_tee – netgraph ``tee'' node type"
---

<p><code>ng_tee</code> – netgraph ``tee'' node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_tee.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>tee</code> node type has a purpose similar to the <a href="/docs/linux/man/1-tee/">tee</a>(1) command. <code>Tee</code> nodes are useful for debugging or “snooping” on a connection between two netgraph nodes. <code>Tee</code> nodes have four hooks, <code>right</code>, <code>left</code>, <code>right2left</code>, and <code>left2right</code>. All data received on <code>right</code> is sent unmodified to <i>both</i> hooks <code>left</code> and <code>right2left</code>. Similarly, all data received on <code>left</code> is sent unmodified to both <code>right</code> and <code>left2right</code>.</p>
<p>Packets may also be received on <code>right2left</code> and <code>left2right</code>; if so, they are forwarded unchanged out hooks <code>right</code> and <code>left</code>, respectively.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>right</var></dt> 
<dd>The connection to the node on the right.</dd> 
<dt><var>left</var></dt> 
<dd>The connection to the node on the left.</dd> 
<dt><var>right2left</var></dt> 
<dd>Tap for right to left traffic.</dd> 
<dt><var>left2right</var></dt> 
<dd>Tap for left to right traffic.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following.</p>
<dl> 
<dt><code>NGM_TEE_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>Get statistics, returned as a <code>struct ng_tee_stats</code>.</dd> 
<dt><code>NGM_TEE_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>Clear statistics.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of an <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected. If both <code>right</code> and <code>left</code> hooks are present, node removes itself from the chain gently, connecting <code>right</code> and <code>left</code> together.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tee/">tee</a>(1), netgraph(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_tee</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
