---
title: "tapset::irq(3)"
name: "tapset-irq"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-irq/"
description: "tapset::irq – systemtap irq tapset"
---

<p>tapset::irq – systemtap irq tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>workqueue.create</b></dt> 
<dd>Creating a new workqueue</dd>
<dd>See <i>probe::workqueue.create</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>workqueue.insert</b></dt> 
<dd>Queuing work on a workqueue</dd>
<dd>See <i>probe::workqueue.insert</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>workqueue.execute</b></dt> 
<dd>Executing deferred work</dd>
<dd>See <i>probe::workqueue.execute</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>workqueue.destroy</b></dt> 
<dd>Destroying workqueue</dd>
<dd>See <i>probe::workqueue.destroy</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>irq_handler.entry</b></dt> 
<dd>Execution of interrupt handler starting</dd>
<dd>See <i>probe::irq_handler.entry</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>irq_handler.exit</b></dt> 
<dd>Execution of interrupt handler completed</dd>
<dd>See <i>probe::irq_handler.exit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>softirq.entry</b></dt> 
<dd>Execution of handler for a pending softirq starting</dd>
<dd>See <i>probe::softirq.entry</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>softirq.exit</b></dt> 
<dd>Execution of handler for a pending softirq completed</dd>
<dd>See <i>probe::softirq.exit</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::workqueue.create</i>(3stap), <i>probe::workqueue.insert</i>(3stap), <i>probe::workqueue.execute</i>(3stap), <i>probe::workqueue.destroy</i>(3stap), <i>probe::irq_handler.entry</i>(3stap), <i>probe::irq_handler.exit</i>(3stap), <i>probe::softirq.entry</i>(3stap), <i>probe::softirq.exit</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
