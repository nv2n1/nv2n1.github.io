---
title: "ng_hole(4)"
name: "ng_hole"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_hole/"
description: "ng_hole – netgraph discard node type"
---

<p><code>ng_hole</code> – netgraph discard node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_hole.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hole</code> node type silently discards all data and control messages it receives. This type is used for testing and debugging.</p> <h2>HOOKS</h2>
<p>A <code>ng_hole</code> node accepts any request to connect, regardless of the hook name, as long as the name is unique.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_HOLE_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and returns the statistics associated with the hook as a <var>struct ng_hole_hookstat</var>.</dd> 
<dt><code>NGM_HOLE_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command takes an ASCII string argument, the hook name, and clears the statistics associated with the hook.</dd> 
<dt><code>NGM_HOLE_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This command is identical to <code>NGM_HOLE_GET_STATS</code>, except that the statistics are also atomically cleared.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_echo(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_hole</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
