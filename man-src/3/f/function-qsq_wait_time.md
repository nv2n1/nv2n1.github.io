---
title: "function::qsq_wait_time(3)"
name: "function-qsq_wait_time"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_wait_time/"
description: "function::qsq_wait_time – Amount of time in queue + service per request"
---

<p>function::qsq_wait_time – Amount of time in queue + service per request</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_wait_time:long(qname:string,scale:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p>
<p><i>scale</i></p>
<p>scale variable to take account for interval fraction</p> <h2>DESCRIPTION</h2>
<p>This function returns the average time in microseconds that it took for a request to be serviced (<b>qs_wait</b> to <b>qa_done</b>).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
