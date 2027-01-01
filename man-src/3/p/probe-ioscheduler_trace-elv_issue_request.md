---
title: "probe::ioscheduler_trace.elv_issue_request(3)"
name: "probe-ioscheduler_trace-elv_issue_request"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ioscheduler_trace-elv_issue_request/"
description: "probe::ioscheduler_trace.elv_issue_request – Fires when a request is"
---

<p>probe::ioscheduler_trace.elv_issue_request – Fires when a request is</p> <h2>SYNOPSIS</h2>
<pre><code>ioscheduler_trace.elv_issue_request </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>elevator_name</i></p>
<p>The type of I/O elevator currently enabled.</p>
<p><i>disk_minor</i></p>
<p>Disk minor number of request.</p>
<p><i>disk_major</i></p>
<p>Disk major no of request.</p>
<p><i>rq</i></p>
<p>Address of request.</p>
<p><i>rq_flags</i></p>
<p>Request flags.</p> <h2>DESCRIPTION</h2>
<p>scheduled.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ioscheduler</i>(3stap)</p>
