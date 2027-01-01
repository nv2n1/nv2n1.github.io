---
title: "probe::ioscheduler.elv_add_request.tp(3)"
name: "probe-ioscheduler-elv_add_request-tp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ioscheduler-elv_add_request-tp/"
description: "probe::ioscheduler.elv_add_request.tp – tracepoint based probe to indicate a request is added to the request queue."
---

<p>probe::ioscheduler.elv_add_request.tp – tracepoint based probe to indicate a request is added to the request queue.</p> <h2>SYNOPSIS</h2>
<pre><code>ioscheduler.elv_add_request.tp </code></pre><h2>VALUES</h2>
<p><i>disk_minor</i></p>
<p>Disk minor number of request.</p>
<p><i>rq_flags</i></p>
<p>Request flags.</p>
<p><i>disk_major</i></p>
<p>Disk major no of request.</p>
<p><i>rq</i></p>
<p>Address of request.</p>
<p><i>elevator_name</i></p>
<p>The type of I/O elevator currently enabled.</p>
<p><i>q</i></p>
<p>Pointer to request queue.</p>
<p><i>name</i></p>
<p>Name of the probe point</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ioscheduler</i>(3stap)</p>
