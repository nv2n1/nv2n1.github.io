---
title: "probe::ioscheduler_trace.unplug_io(3)"
name: "probe-ioscheduler_trace-unplug_io"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ioscheduler_trace-unplug_io/"
description: "probe::ioscheduler_trace.unplug_io – Fires when a request queue is unplugged;"
---

<p>probe::ioscheduler_trace.unplug_io – Fires when a request queue is unplugged;</p> <h2>SYNOPSIS</h2>
<pre><code>ioscheduler_trace.unplug_io </code></pre><h2>VALUES</h2>
<p><i>rq_queue</i></p>
<p>request queue</p>
<p><i>name</i></p>
<p>Name of the probe point</p> <h2>DESCRIPTION</h2>
<p>Either, when number of pending requests in the queue exceeds threshold or, upon expiration of timer that was activated when queue was plugged.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ioscheduler</i>(3stap)</p>
