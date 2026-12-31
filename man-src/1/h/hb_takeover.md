---

title: "hb_takeover(1)"
name: "hb_takeover"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hb_takeover/"
description: "hb_takeover – issues a failover request to the cluster manager"
---

<p>hb_takeover – issues a failover request to the cluster manager</p> <h2>SYNOPSIS</h2>
<pre><code>hb_takeover [all|foreign|local|failback]</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Warning</b>
</p><p>This command is deprecated. It is only suitable for legacy Heartbeat clusters without Pacemaker enabled. In Pacemaker-enabled clusters, the <b>crm</b>(8) shell supports switching individual nodes into standby mode, and replaces <b>hb_takeover</b>.</p>
 <p><b>/usr/share/heartbeat/hb_takeover</b> issues a request to the cluster to move resources to the node where it is invoked, from the other node. Issuing <b>hb_takeover</b> on the current node is equivalent to performing <b>hb_standby</b> on the other node.</p> <h2>CAVEATS</h2>
<p><b>hb_takeover</b> is only usable in R1-style configurations (i.e., those configured using the haresources file).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-hb_standby/">hb_standby</a></b>(1), <b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/1-cl_status/">cl_status</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>hb_takeover</p>
<p><b>Guochun Shi</b> &lt;gshi@ncsa.uiuc.edu&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
