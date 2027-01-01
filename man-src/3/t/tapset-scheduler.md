---
title: "tapset::scheduler(3)"
name: "tapset-scheduler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-scheduler/"
description: "tapset::scheduler – systemtap scheduler tapset"
---

<p>tapset::scheduler – systemtap scheduler tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>scheduler.cpu_off</b></dt> 
<dd>Process is about to stop running on a cpu</dd>
<dd>See <i>probe::scheduler.cpu_off</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.cpu_on</b></dt> 
<dd>Process is beginning execution on a cpu</dd>
<dd>See <i>probe::scheduler.cpu_on</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.tick</b></dt> 
<dd>Schedulers internal tick, a processes timeslice accounting is updated</dd>
<dd>See <i>probe::scheduler.tick</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.balance</b></dt> 
<dd>A cpu attempting to find more work.</dd>
<dd>See <i>probe::scheduler.balance</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.ctxswitch</b></dt> 
<dd>A context switch is occuring.</dd>
<dd>See <i>probe::scheduler.ctxswitch</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.kthread_stop</b></dt> 
<dd>A thread created by kthread_create is being stopped</dd>
<dd>See <i>probe::scheduler.kthread_stop</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.kthread_stop.return</b></dt> 
<dd>A kthread is stopped and gets the return value</dd>
<dd>See <i>probe::scheduler.kthread_stop.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.wait_task</b></dt> 
<dd>Waiting on a task to unschedule (become inactive)</dd>
<dd>See <i>probe::scheduler.wait_task</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.wakeup</b></dt> 
<dd>Task is woken up</dd>
<dd>See <i>probe::scheduler.wakeup</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.wakeup_new</b></dt> 
<dd>Newly created task is woken up for the first time</dd>
<dd>See <i>probe::scheduler.wakeup_new</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.migrate</b></dt> 
<dd>Task migrating across cpus</dd>
<dd>See <i>probe::scheduler.migrate</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.process_free</b></dt> 
<dd>Scheduler freeing a data structure for a process</dd>
<dd>See <i>probe::scheduler.process_free</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.process_exit</b></dt> 
<dd>Process exiting</dd>
<dd>See <i>probe::scheduler.process_exit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.process_wait</b></dt> 
<dd>Scheduler starting to wait on a process</dd>
<dd>See <i>probe::scheduler.process_wait</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.process_fork</b></dt> 
<dd>Process forked</dd>
<dd>See <i>probe::scheduler.process_fork</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scheduler.signal_send</b></dt> 
<dd>Sending a signal</dd>
<dd>See <i>probe::scheduler.signal_send</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::scheduler.cpu_off</i>(3stap), <i>probe::scheduler.cpu_on</i>(3stap), <i>probe::scheduler.tick</i>(3stap), <i>probe::scheduler.balance</i>(3stap), <i>probe::scheduler.ctxswitch</i>(3stap), <i>probe::scheduler.kthread_stop</i>(3stap), <i>probe::scheduler.kthread_stop.return</i>(3stap), <i>probe::scheduler.wait_task</i>(3stap), <i>probe::scheduler.wakeup</i>(3stap), <i>probe::scheduler.wakeup_new</i>(3stap), <i>probe::scheduler.migrate</i>(3stap), <i>probe::scheduler.process_free</i>(3stap), <i>probe::scheduler.process_exit</i>(3stap), <i>probe::scheduler.process_wait</i>(3stap), <i>probe::scheduler.process_fork</i>(3stap), <i>probe::scheduler.signal_send</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
