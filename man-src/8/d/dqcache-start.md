---
title: "dqcache-start(8)"
name: "dqcache-start"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dqcache-start/"
description: "dqcache-start – wrapper for dqcache daemon"
---

<p>dqcache-start – wrapper for dqcache daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dqcache-start root-directory account child</code></pre><h2>DESCRIPTION</h2>
<p><b>dqcache</b> is designed to run under daemontools. <b>dqcache-start</b> is a wrapper and allows running under e.g. systemd.</p>
<p><b>dqcache-start</b> sets $ROOT,$UID,$GID env. variables, sets appropriate permissions in $ROOT directory and runs <b>dqcache</b></p> <h2>EXAMPLE</h2>
<pre>dqcache-start /etc/dqcache/root dqcache dqcache</pre> <h2>SEE ALSO</h2>
<p><b>dqcache</b>(8)</p>

<pre>https://mojzis.com/software/dq
https://dnscurve.org/</pre>
