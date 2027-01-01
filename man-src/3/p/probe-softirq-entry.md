---
title: "probe::softirq.entry(3)"
name: "probe-softirq-entry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-softirq-entry/"
description: "probe::softirq.entry – Execution of handler for a pending softirq starting"
---

<p>probe::softirq.entry – Execution of handler for a pending softirq starting</p> <h2>SYNOPSIS</h2>
<pre><code>softirq.entry </code></pre><h2>VALUES</h2>
<p><i>vec_nr</i></p>
<p>softirq vector number</p>
<p><i>action</i></p>
<p>pointer to softirq handler just about to execute</p>
<p><i>h</i></p>
<p>struct softirq_action* for current pending softirq</p>
<p><i>vec</i></p>
<p>softirq_action vector</p> <h2>SEE ALSO0</h2>
<p><i>tapset::irq</i>(3stap)</p>
