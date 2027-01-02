---
title: "garb-systemd(8)"
name: "garb-systemd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-garb-systemd/"
description: "garb-systemd – systemd start helper for arbitrator daemon"
---

<p>garb-systemd – systemd start helper for arbitrator daemon</p> <h2>SYNOPSIS</h2>
<pre><code>garb-systemd {start}</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple wrapper for garbd written in shell script, which facilitates starting garbd via systemd. While starting garbd, settings are applied from /etc/sysconfig/garb or from environment variables GALERA_NODES, GALERA_GROUP, GALERA_PORT, GALERA_OPTIONS and LOG_FILE.</p>
<p>For more information, view the source code and read more at https://galeracluster.com/library/documentation/arbitrator.html</p>
 <h2>BUGS</h2>
<p>See Galera bug tracker at https://github.com/codership/galera</p>
 <h2>AUTHOR</h2>
<p>Codership Oy &lt;info at codership dot com&gt;</p>
