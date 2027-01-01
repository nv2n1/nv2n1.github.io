---
title: "probe::irq_handler.exit(3)"
name: "probe-irq_handler-exit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-irq_handler-exit/"
description: "probe::irq_handler.exit – Execution of interrupt handler completed"
---

<p>probe::irq_handler.exit – Execution of interrupt handler completed</p> <h2>SYNOPSIS</h2>
<pre><code>irq_handler.exit </code></pre><h2>VALUES</h2>
<p><i>next_irqaction</i></p>
<p>pointer to next irqaction for shared interrupts</p>
<p><i>irq</i></p>
<p>interrupt number</p>
<p><i>ret</i></p>
<p>return value of the handler</p>
<p><i>flags_str</i></p>
<p>symbolic string representation of IRQ flags</p>
<p><i>dir</i></p>
<p>pointer to the proc/irq/NN/name entry</p>
<p><i>thread_fn</i></p>
<p>interrupt handler function for threaded interrupts</p>
<p><i>thread_flags</i></p>
<p>Flags related to thread</p>
<p><i>thread</i></p>
<p>thread pointer for threaded interrupts</p>
<p><i>dev_name</i></p>
<p>name of device</p>
<p><i>flags</i></p>
<p>flags for IRQ handler</p>
<p><i>handler</i></p>
<p>interrupt handler function that was executed</p>
<p><i>dev_id</i></p>
<p>Cookie to identify device</p>
<p><i>action</i></p>
<p>struct irqaction*</p> <h2>SEE ALSO0</h2>
<p><i>tapset::irq</i>(3stap)</p>
