---
title: "function::qsq_print(3)"
name: "function-qsq_print"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_print/"
description: "function::qsq_print – Prints a line of statistics for the given queue"
---

<p>function::qsq_print – Prints a line of statistics for the given queue</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_print(qname:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p> <h2>DESCRIPTION</h2>
<p>This function prints a line containing the following</p> <h2>STATISTICS FOR THE GIVEN QUEUE</h2>
<p>the queue name, the average rate of requests per second, the average wait queue length, the average time on the wait queue, the average time to service a request, the percentage of time the wait queue was used, and the percentage of time request was being serviced.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
