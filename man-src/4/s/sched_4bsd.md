---
title: "sched_4bsd(4)"
name: "sched_4bsd"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sched_4bsd/"
description: "sched_4bsd – 4.4BSD scheduler"
---

<p><code>sched_4bsd</code> – 4.4BSD scheduler</p> <h2>SYNOPSIS</h2>
<pre><code>options SCHED_4BSD</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sched_4bsd</code> scheduler is the traditional system scheduler, providing both high throughput and solid interactive response in the presence of load.</p>
<p>The following sysctls are relevant to the operation of <code>sched_4bsd</code>:</p>
<dl> 
<dt><var>kern.sched.name</var></dt> 
<dd>This read-only sysctl reports the name of the active scheduler.</dd> 
<dt><var>kern.sched.quantum</var></dt> 
<dd>This read-write sysctl reports or sets the length of the quantum (in micro-seconds) granted to a thread.</dd> 
<dt><var>kern.sched.ipiwakeup.enabled</var></dt> 
<dd>This read-write sysctl sets whether or not the scheduler will generate an inter-processor interrupt (IPI) to an idle CPU when a thread is woken up. Otherwise, idle CPUs will wait until the next clock tick before looking for new work.</dd> 
<dt><var>kern.sched.preemption</var></dt> 
<dd>This read-only sysctl reports whether or not the kernel is configured to support preemption, which reduces the latency to run lower priority threads on wakeup.</dd>
</dl>
<p>Some sysctls will be available only on systems supporting SMP.</p> <h2>SEE ALSO</h2>
<p>sched_ule(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>sched_4bsd</code> scheduler has been present, in various forms, since the inception of BSD.</p> <h2>BUGS</h2>
<p>While a highly robust and time-tested scheduler, <code>sched_4bsd</code> lacks specific knowledge of how to schedule advantageously in non-symmetric processor configurations, such as hyper-threading.</p>
