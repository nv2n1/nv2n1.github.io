---
title: "probe::softirq.exit(3)"
name: "probe-softirq-exit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-softirq-exit/"
description: "probe::softirq.exit – Execution of handler for a pending softirq completed"
---

<p>probe::softirq.exit – Execution of handler for a pending softirq completed</p> <h2>SYNOPSIS</h2>
<pre><code>softirq.exit </code></pre><h2>VALUES</h2>
<p><i>vec</i></p>
<p>softirq_action vector</p>
<p><i>h</i></p>
<p>struct softirq_action* for just executed softirq</p>
<p><i>vec_nr</i></p>
<p>softirq vector number</p>
<p><i>action</i></p>
<p>pointer to softirq handler that just finished execution</p> <h2>SEE ALSO0</h2>
<p><i>tapset::irq</i>(3stap)</p>
