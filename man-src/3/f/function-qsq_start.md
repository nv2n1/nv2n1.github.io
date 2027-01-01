---
title: "function::qsq_start(3)"
name: "function-qsq_start"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_start/"
description: "function::qsq_start – Function to reset the stats for a queue"
---

<p>function::qsq_start – Function to reset the stats for a queue</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_start(qname:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>the name of the service that finished</p> <h2>DESCRIPTION</h2>
<p>This function resets the statistics counters for the given queue, and restarts tracking from the moment the function was called. This function is also used to create intialize a queue.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
