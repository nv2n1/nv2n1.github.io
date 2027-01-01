---
title: "tapset::queue_stats(3)"
name: "tapset-queue_stats"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-queue_stats/"
description: "tapset::queue_stats – systemtap queue_stats tapset"
---

<p>tapset::queue_stats – systemtap queue_stats tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>qs_wait</b></dt> 
<dd>Function to record enqueue requests</dd>
<dd>See <i>function::qs_wait</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qs_run</b></dt> 
<dd>Function to record being moved from wait queue to being serviced</dd>
<dd>See <i>function::qs_run</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qs_done</b></dt> 
<dd>Function to record finishing request</dd>
<dd>See <i>function::qs_done</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_start</b></dt> 
<dd>Function to reset the stats for a queue</dd>
<dd>See <i>function::qsq_start</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_utilization</b></dt> 
<dd>Fraction of time that any request was being serviced</dd>
<dd>See <i>function::qsq_utilization</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_blocked</b></dt> 
<dd>Returns the time reqest was on the wait queue</dd>
<dd>See <i>function::qsq_blocked</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_wait_queue_length</b></dt> 
<dd>length of wait queue</dd>
<dd>See <i>function::qsq_wait_queue_length</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_service_time</b></dt> 
<dd>Amount of time per request service</dd>
<dd>See <i>function::qsq_service_time</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_wait_time</b></dt> 
<dd>Amount of time in queue + service per request</dd>
<dd>See <i>function::qsq_wait_time</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_throughput</b></dt> 
<dd>Number of requests served per unit time</dd>
<dd>See <i>function::qsq_throughput</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>qsq_print</b></dt> 
<dd>Prints a line of statistics for the given queue</dd>
<dd>See <i>function::qsq_print</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::qs_wait</i>(3stap), <i>function::qs_run</i>(3stap), <i>function::qs_done</i>(3stap), <i>function::qsq_start</i>(3stap), <i>function::qsq_utilization</i>(3stap), <i>function::qsq_blocked</i>(3stap), <i>function::qsq_wait_queue_length</i>(3stap), <i>function::qsq_service_time</i>(3stap), <i>function::qsq_wait_time</i>(3stap), <i>function::qsq_throughput</i>(3stap), <i>function::qsq_print</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
