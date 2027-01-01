---
title: "function::qsq_wait_queue_length(3)"
name: "function-qsq_wait_queue_length"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_wait_queue_length/"
description: "function::qsq_wait_queue_length – length of wait queue"
---

<p>function::qsq_wait_queue_length – length of wait queue</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_wait_queue_length:long(qname:string,scale:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p>
<p><i>scale</i></p>
<p>scale variable to take account for interval fraction</p> <h2>DESCRIPTION</h2>
<p>This function returns the average length of the wait queue</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
