---

title: "hb_delnode(1)"
name: "hb_delnode"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb_delnode/"
description: "hb_delnode – sends a message to a Heartbeat cluster to remove one or more nodes"
---

<p>hb_delnode – sends a message to a Heartbeat cluster to remove one or more nodes</p> <h2>SYNOPSIS</h2>
<pre><code>hb_delnode node [node] [node]</code></pre><h2>DESCRIPTION</h2>
<p>/usr/share/heartbeat/hb_delnode removes a node, or multiple nodes, from the cluster configuration. If there is any node in the arguments that is currently not a cluster member, the command fails and no nodes are removed.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>--help</b></p>
<p>Issues a brief usage message.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hb_addnode/">hb_addnode</a></b>(1), <b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/1-cl_status/">cl_status</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>hb_delnode</p>
<p><b>Guochun Shi</b> &lt;gshi@ncsa.uiuc.edu&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
