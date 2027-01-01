---
title: "probe::ioscheduler.elv_next_request.return(3)"
name: "probe-ioscheduler-elv_next_request-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ioscheduler-elv_next_request-return/"
description: "probe::ioscheduler.elv_next_request.return – Fires when a request retrieval issues a return signal"
---

<p>probe::ioscheduler.elv_next_request.return – Fires when a request retrieval issues a return signal</p> <h2>SYNOPSIS</h2>
<pre><code>ioscheduler.elv_next_request.return </code></pre><h2>VALUES</h2>
<p><i>disk_minor</i></p>
<p>Disk minor number of the request</p>
<p><i>rq</i></p>
<p>Address of the request</p>
<p><i>disk_major</i></p>
<p>Disk major number of the request</p>
<p><i>rq_flags</i></p>
<p>Request flags</p>
<p><i>name</i></p>
<p>Name of the probe point</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ioscheduler</i>(3stap)</p>
