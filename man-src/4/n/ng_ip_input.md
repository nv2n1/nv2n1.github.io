---
title: "ng_ip_input(4)"
name: "ng_ip_input"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ip_input/"
description: "ng_ip_input – netgraph IP input node type"
---

<p><code>ng_ip_input</code> – netgraph IP input node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_ip_input.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ip_input</code> node type takes all received packets and queues them into the IP in input processing subsystem.</p> <h2>HOOKS</h2>
<p>An <code>ng_ip_input</code> node accepts any request to connect, regardless of the hook name, as long as the name is unique.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports only the generic control messages. Other control messages are silently discarded.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_ip_input</code> node type was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Brooks Davis &lt;<a href="mailto:brooks@FreeBSD.org">brooks@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>The <code>ng_ip_input</code> node type should probably keep some sort of statistics.</p>
