---
title: "ng_hub(4)"
name: "ng_hub"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_hub/"
description: "ng_hub – packet distribution netgraph node type"
---

<p><code>ng_hub</code> – packet distribution netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_hub.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hub</code> node type provides a simple mechanism for distributing packets over several links. Packets received on any of the hooks are forwarded out the other hooks. Packets are not altered in any way.</p> <h2>HOOKS</h2>
<p>A <code>hub</code> node accepts any request to connect, regardless of the hook name, as long as the name is unique.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_HUB_SET_PERSISTENT</code> (<code>setpersistent</code>)</dt> 
<dd>This command sets the persistent flag on the node, and takes no arguments.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected. Setting the persistent flag via a <code>NGM_HUB_SET_PERSISTENT</code> control message disables automatic node shutdown when the last hook gets disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_bridge(4), ng_ether(4), ng_one2many(4), ngctl(8), nghook(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_hub</code> node type appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>Ruslan Ermilov &lt;<a href="mailto:ru@FreeBSD.org">ru@FreeBSD.org</a>&gt;</p>
