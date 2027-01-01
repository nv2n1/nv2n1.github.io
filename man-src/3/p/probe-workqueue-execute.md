---
title: "probe::workqueue.execute(3)"
name: "probe-workqueue-execute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-workqueue-execute/"
description: "probe::workqueue.execute – Executing deferred work"
---

<p>probe::workqueue.execute – Executing deferred work</p> <h2>SYNOPSIS</h2>
<pre><code>workqueue.execute </code></pre><h2>VALUES</h2>
<p><i>work</i></p>
<p>work_struct* being executed</p>
<p><i>wq_thread</i></p>
<p>task_struct of the workqueue thread</p>
<p><i>work_func</i></p>
<p>pointer to handler function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::irq</i>(3stap)</p>
