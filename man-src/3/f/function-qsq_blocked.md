---
title: "function::qsq_blocked(3)"
name: "function-qsq_blocked"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-qsq_blocked/"
description: "function::qsq_blocked – Returns the time reqest was on the wait queue"
---

<p>function::qsq_blocked – Returns the time reqest was on the wait queue</p> <h2>SYNOPSIS</h2>
<pre><code>    qsq_blocked:long(qname:string,scale:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>qname</i></p>
<p>queue name</p>
<p><i>scale</i></p>
<p>scale variable to take account for interval fraction</p> <h2>DESCRIPTION</h2>
<p>This function returns the fraction of elapsed time during which one or more requests were on the wait queue.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::queue_stats</i>(3stap)</p>
