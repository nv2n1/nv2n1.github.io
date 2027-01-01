---
title: "function::qsq_service_time(3)"
name: "function-qsq_service_time"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_service_time/"
description: "function::qsq_service_time – Amount of time per request service"
---

<p>function::qsq_service_time – Amount of time per request service</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_service_time:long(qname:string,scale:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p>
<p><i>scale</i></p>
<p>scale variable to take account for interval fraction</p> <h2>DESCRIPTION</h2>
<p>This function returns the average time in microseconds required to service a request once it is removed from the wait queue.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
