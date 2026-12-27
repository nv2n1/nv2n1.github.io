---
title: "meatclient(8)"
name: "meatclient"
section: "8"
letter: "m"
url: "/docs/linux/man/8-meatclient/"
description: "meatclient – Manually confirm that a node has been removed from the cluster"
---

<p>meatclient – Manually confirm that a node has been removed from the cluster</p> <h2>SYNOPSIS</h2>
<pre><code>meatclient -c nodename</code></pre><h2>DESCRIPTION</h2>
<p><b>meatclient</b> confirms that a node has been manually removed from the cluster. It instructs the cluster manager, via the meatware STONITH plugin, that it is safe to continue cluster operations.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-c</b> <i>nodename</i></p>
<p><i>nodename</i> is the name of the cluster node that has been fenced.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b><a href="/docs/linux/man/8-stonith/">stonith</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Gregor Binder</b> &lt;gbinder@sysfive.com&gt;</p>
<p>meatclient</p>
<p><b>Michael Mörz</b> &lt;mimem@debian.org&gt;</p>
<p>man page</p>
<p><b>Simon Horman</b> &lt;horms@vergenet.net&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
