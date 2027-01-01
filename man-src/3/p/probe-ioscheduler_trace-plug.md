---
title: "probe::ioscheduler_trace.plug(3)"
name: "probe-ioscheduler_trace-plug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ioscheduler_trace-plug/"
description: "probe::ioscheduler_trace.plug – Fires when a request queue is plugged;"
---

<p>probe::ioscheduler_trace.plug – Fires when a request queue is plugged;</p> <h2>SYNOPSIS</h2>
<pre><code>ioscheduler_trace.plug </code></pre><h2>VALUES</h2>
<p><i>rq_queue</i></p>
<p>request queue</p>
<p><i>name</i></p>
<p>Name of the probe point</p> <h2>DESCRIPTION</h2>
<p>ie, requests in the queue cannot be serviced by block driver.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ioscheduler</i>(3stap)</p>
