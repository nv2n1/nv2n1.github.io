---
title: "probe::workqueue.insert(3)"
name: "probe-workqueue-insert"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-workqueue-insert/"
description: "probe::workqueue.insert – Queuing work on a workqueue"
---

<p>probe::workqueue.insert – Queuing work on a workqueue</p> <h2>SYNOPSIS</h2>
<pre><code>workqueue.insert </code></pre><h2>VALUES</h2>
<p><i>work</i></p>
<p>work_struct* being queued</p>
<p><i>wq_thread</i></p>
<p>task_struct of the workqueue thread</p>
<p><i>work_func</i></p>
<p>pointer to handler function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::irq</i>(3stap)</p>
