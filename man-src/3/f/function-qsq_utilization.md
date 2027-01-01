---
title: "function::qsq_utilization(3)"
name: "function-qsq_utilization"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_utilization/"
description: "function::qsq_utilization – Fraction of time that any request was being serviced"
---

<p>function::qsq_utilization – Fraction of time that any request was being serviced</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_utilization:long(qname:string,scale:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p>
<p><i>scale</i></p>
<p>scale variable to take account for interval fraction</p> <h2>DESCRIPTION</h2>
<p>This function returns the average time in microseconds that at least one request was being serviced.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
