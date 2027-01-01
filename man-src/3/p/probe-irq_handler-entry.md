---
title: "probe::irq_handler.entry(3)"
name: "probe-irq_handler-entry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-irq_handler-entry/"
description: "probe::irq_handler.entry – Execution of interrupt handler starting"
---

<p>probe::irq_handler.entry – Execution of interrupt handler starting</p> <h2>SYNOPSIS</h2>
<pre><code>irq_handler.entry </code></pre><h2>VALUES</h2>
<p><i>thread_fn</i></p>
<p>interrupt handler function for threaded interrupts</p>
<p><i>thread_flags</i></p>
<p>Flags related to thread</p>
<p><i>dir</i></p>
<p>pointer to the proc/irq/NN/name entry</p>
<p><i>flags</i></p>
<p>Flags for IRQ handler</p>
<p><i>thread</i></p>
<p>thread pointer for threaded interrupts</p>
<p><i>dev_name</i></p>
<p>name of device</p>
<p><i>dev_id</i></p>
<p>Cookie to identify device</p>
<p><i>handler</i></p>
<p>interrupt handler function</p>
<p><i>action</i></p>
<p>struct irqaction* for this interrupt num</p>
<p><i>next_irqaction</i></p>
<p>pointer to next irqaction for shared interrupts</p>
<p><i>irq</i></p>
<p>irq number</p>
<p><i>flags_str</i></p>
<p>symbolic string representation of IRQ flags</p> <h2>SEE ALSO0</h2>
<p><i>tapset::irq</i>(3stap)</p>
