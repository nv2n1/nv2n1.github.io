---
title: "devlink-monitor(8)"
name: "devlink-monitor"
section: "8"
letter: "d"
url: "/docs/linux/man/8-devlink-monitor/"
description: "devlink-monitor – state monitoring"
---

<p>devlink-monitor – state monitoring</p> <h2>SYNOPSIS</h2>
<pre><code>devlink monitor [ all | OBJECT-LIST ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>devlink</b> utility can monitor the state of devlink devices and ports continuously. This option has a slightly different format. Namely, the <b>monitor</b> command is the first in the command line and then the object list.</p>
<p><i>OBJECT-LIST</i> is the list of object types that we want to monitor. It may contain <b>dev</b>, <b>port</b>, <b>health</b>, <b>trap</b>, <b>trap-group</b>, <b>trap-policer</b>.</p>
<p><b>devlink</b> opens Devlink Netlink socket, listens on it and dumps state changes.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-devlink/">devlink</a></b>(8), <b><a href="/docs/linux/man/8-devlink-dev/">devlink-dev</a></b>(8), <b><a href="/docs/linux/man/8-devlink-sb/">devlink-sb</a></b>(8), <b><a href="/docs/linux/man/8-devlink-port/">devlink-port</a></b>(8), <b><a href="/docs/linux/man/8-devlink-health/">devlink-health</a></b>(8), <b><a href="/docs/linux/man/8-devlink-trap/">devlink-trap</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Jiri Pirko &lt;jiri@mellanox.com&gt;</p>
