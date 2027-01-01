---
title: "ng_gif_demux(4)"
name: "ng_gif_demux"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_gif_demux/"
description: "ng_gif_demux – demultiplexer for packets from ng_gif(4) nodes"
---

<p><code>ng_gif_demux</code> – demultiplexer for packets from ng_gif(4) nodes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_gif_demux.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ng_gif_demux</code> netgraph node type demultiplexes the output from ng_gif(4) nodes in the netgraph(4) networking subsystem.</p>
<p>The <code>gif</code> hook is meant to be connected to the <code>lower</code> or <code>orphans</code> hook of an ng_gif(4) node. The <code>inet</code>, <code>inet6</code>, <code>atalk</code>, <code>ipx</code>, <code>atm</code>, <code>natm</code>, and <code>ns</code> hooks output frames of the given type when they are received on the <code>gif</code> hook. When a frame is received on one of these hooks, it is encapsulated and sent out the <code>gif</code> hook.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>gif</var></dt> 
<dd>Connection to the <code>lower</code> or <code>orphans</code> hook of an ng_gif(4) node.</dd> 
<dt><var>inet</var></dt> 
<dd>Hook for input and output of IP frames.</dd> 
<dt><var>inet6</var></dt> 
<dd>Hook for input and output of IPv6 frames.</dd> 
<dt><var>atalk</var></dt> 
<dd>Hook for input and output of AppleTalk frames.</dd> 
<dt><var>ipx</var></dt> 
<dd>Hook for input and output of IPX frames.</dd> 
<dt><var>atm</var></dt> 
<dd>Hook for input and output of ATM frames.</dd> 
<dt><var>natm</var></dt> 
<dd>Hook for input and output of NATM frames.</dd> 
<dt><var>ns</var></dt> 
<dd>Hook for input and output of NS frames.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages.</p> <h2>SEE ALSO</h2>
<p>gif(4), netgraph(4), netintro(4), ng_gif(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8), nghook(8)</p> <h2>AUTHORS</h2>
<p>Brooks Davis &lt;<a href="mailto:brooks@FreeBSD.org">brooks@FreeBSD.org</a>&gt;</p>
