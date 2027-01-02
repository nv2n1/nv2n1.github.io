---
title: "criticalstat-bpfcc(8)"
name: "criticalstat-bpfcc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-criticalstat-bpfcc/"
description: "criticalstat – A tracer to find and report long atomic critical sections in kernel"
---

<p>criticalstat – A tracer to find and report long atomic critical sections in kernel</p> <h2>SYNOPSIS</h2>
<pre><code>criticalstat [-h] [-p] [-i] [-d DURATION]</code></pre><h2>DESCRIPTION</h2>
<p>criticalstat traces and reports occurrences of atomic critical sections in the kernel with useful stacktraces showing the origin of them. Such critical sections frequently occur due to use of spinlocks, or if interrupts or preemption were explicitly disabled by a driver. IRQ routines in Linux are also executed with interrupts disabled. There are many reasons. Such critical sections are a source of long latency/responsive issues for real-time systems.</p>
<p>This works by probing the preempt/irq and cpuidle tracepoints in the kernel. Since this uses BPF, only the root user can use this tool. Further, the kernel has to be built with certain CONFIG options enabled. See below.</p>
 <h2>REQUIREMENTS</h2>
<p>Enable following kernel configurations based on which kernel version you use. <br/> - CONFIG_DEBUG_PREEMPT <br/> - CONFIG_PREEMPT_TRACER</p>
<p> <br/> For kernel 4.19 and later: <br/> - CONFIG_PREEMPTIRQ_TRACEPOINTS <br/> - CONFIG_TRACE_IRQFLAGS <br/> - CONFIG_TRACE_PREEMPT_TOGGLE</p>
<p> <br/> For kernel 4.15 to 4.18: <br/> - CONFIG_PREEMPTIRQ_EVENTS <br/> - CONFIG_PROVE_LOCKING <br/> - CONFIG_DEBUG_PREEMPT Additionally, the following options should be turned off on older kernels: <br/> - CONFIG_LOCKDEP</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p</dt> 
<dd>Find long sections where preemption was disabled on local CPU.</dd> 
<dt>-i</dt> 
<dd>Find long sections where interrupt was disabled on local CPU.</dd> 
<dt>-d DURATION</dt> 
<dd>Only identify sections that are longer than DURATION in microseconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Run with default options: irq disabled for more than 100 uS</dt> 
<dd># <b>criticalstat</b></dd> 
<dt>Find sections with preemption disabled for more than 100 uS.</dt> 
<dd># <b>criticalstat -p</b></dd> 
<dt>Find sections with IRQ disabled for more than 500 uS.</dt> 
<dd># <b>criticalstat -d 500</b></dd> 
<dt>Find sections with preemption disabled for more than 500 uS.</dt> 
<dd># <b>criticalstat -p -d 500</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>This tool can cause overhead if the application is spending a lot of time in kernel mode. The overhead is variable but can be 2-4% of performance degradation. If overhead is seen to be too much, please pass a higher DURATION to the -d option to filter more aggressively.</p>
 <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Joel Fernandes</p> <h2>SEE ALSO</h2>
<p>Linux kernel's preemptoff and irqoff tracers.</p>
