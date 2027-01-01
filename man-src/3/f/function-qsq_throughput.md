---
title: "function::qsq_throughput(3)"
name: "function-qsq_throughput"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_throughput/"
description: "function::qsq_throughput – Number of requests served per unit time"
---

<p>function::qsq_throughput – Number of requests served per unit time</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_throughput:long(qname:string,scale:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p>
<p><i>scale</i></p>
<p>scale variable to take account for interval fraction</p> <h2>DESCRIPTION</h2>
<p>This function returns the average number or requests served per microsecond.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
