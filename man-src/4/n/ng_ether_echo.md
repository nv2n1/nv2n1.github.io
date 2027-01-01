---
title: "ng_ether_echo(4)"
name: "ng_ether_echo"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ether_echo/"
description: "ng_ether_echo – netgraph ether_echo node type"
---

<p><code>ng_ether_echo</code> – netgraph ether_echo node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_ether_echo.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ether_echo</code> node type reflects all data and control messages back to the sender. It assumes (and does not check) that the packet is an ethernet frame, and swaps the source and destination addresses before echoing it. This node type is used for testing and debugging.</p> <h2>HOOKS</h2>
<p>A <code>ether_echo</code> node accepts any request to connect, regardless of the hook name, as long as the name is unique.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages. Any other control messages are reflected back to the sender.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_echo(4), ng_ether(4), ng_hole(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_ether_echo</code> node type was implemented in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p>
