---
title: "ng_gif(4)"
name: "ng_gif"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_gif/"
description: "ng_gif – generic tunnel interface netgraph node type"
---

<p><code>ng_gif</code> – generic tunnel interface netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_gif.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ng_gif</code> netgraph node type allows gif(4) interfaces to interact with the netgraph(4) networking subsystem. Once the <code>ng_gif</code> module is loaded in the kernel, a node is automatically created for each gif(4) interface in the system. Each node will attempt to name itself with the same name as the associated interface. All <code>ng_gif</code> nodes are persistent for as long as the interface itself exists.</p>
<p>Two hooks are supported: <code>lower</code> and <code>orphans</code>. The hook name <code>divert</code> may be used as an alias for <code>lower</code>, and is provided for compatibility with ng_ether(4). In reality the two names represent the same hook.</p>
<p>The <code>lower</code> hook is a connection to the raw gif(4) device. When connected, all incoming packets are diverted out this hook. Writing to this hook results in a raw encapsulated packet being transmitted by the device. Normal outgoing packets are not affected by <code>lower</code> being connected.</p>
<p>The <code>orphans</code> hook is equivalent to <code>lower</code>, except that only unrecognized packets (that would otherwise be discarded) are written to the hook, and normal incoming traffic is unaffected. At most one of <code>orphans</code> and <code>lower</code> may be connected at any time.</p>
<p>In all cases, frames are raw packets with the address family of the packet attached to the front.</p>
<p>When no hooks are connected, packets flow normally upwards and downwards.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>lower</var></dt> 
<dd>Connection to the lower device link layer.</dd> 
<dt><var>orphans</var></dt> 
<dd>Like <code>lower</code>, but only receives unrecognized packets.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages.</p> <h2>EXAMPLES</h2>
<p>This command dumps all unrecognized packets received by the <code>gif0</code> interface to standard output decoded in hex and ASCII:</p>

<p><code>nghook -a gif0: orphans</code></p> <h2>SEE ALSO</h2>
<p>gif(4), netgraph(4), netintro(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8), nghook(8)</p> <h2>AUTHORS</h2>
<p>Brooks Davis &lt;<a href="mailto:brooks@FreeBSD.org">brooks@FreeBSD.org</a>&gt;</p>
