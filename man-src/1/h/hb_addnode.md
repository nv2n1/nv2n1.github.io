---

title: "hb_addnode(1)"
name: "hb_addnode"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb_addnode/"
description: "hb_addnode – sends a message to a Heartbeat cluster to add new nodes"
---

<p>hb_addnode – sends a message to a Heartbeat cluster to add new nodes</p> <h2>SYNOPSIS</h2>
<pre><code>hb_addnode node [node] [node]</code></pre><h2>DESCRIPTION</h2>
<p>/usr/share/heartbeat/hb_addnode adds a new node, or multiple nodes, to the cluster configuration. If there is any node in the arguments that is already a cluster member, the command fails and no nodes are added.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>--help</b></p>
<p>Issues a brief usage message.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hb_delnode/">hb_delnode</a></b>(1), <b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/1-cl_status/">cl_status</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>hb_delnode</p>
<p><b>Guochun Shi</b> &lt;gshi@ncsa.uiuc.edu&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
