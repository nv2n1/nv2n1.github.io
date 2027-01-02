---
title: "softirqs-bpfcc(8)"
name: "softirqs-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-softirqs-bpfcc/"
description: "softirqs – Measure soft IRQ (soft interrupt) event time. Uses Linux eBPF/bcc."
---

<p>softirqs – Measure soft IRQ (soft interrupt) event time. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>softirqs [-h] [-T] [-N] [-C] [-d] [-c CPU] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This summarizes the time spent servicing soft IRQs (soft interrupts), and can show this time as either totals or histogram distributions. A system-wide summary of this time is shown by the %soft column of <a href="/docs/linux/man/1-mpstat/">mpstat</a>(1), and soft IRQ event counts (but not times) are available in /proc/softirqs.</p>
<p>This tool uses the irq:softirq_enter and irq:softirq_exit kernel tracepoints, which is a stable tracing mechanism. BPF programs can attach to tracepoints from Linux 4.7 only. An older version of this tool is available in tools/old, and uses kprobes instead of tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-N</dt> 
<dd>Output in nanoseconds.</dd> 
<dt>-C</dt> 
<dd>Show the number of soft irq events.</dd> 
<dt>-d</dt> 
<dd>Show IRQ time distribution as histograms.</dd> 
<dt>-c CPU</dt> 
<dd>Trace on this CPU only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Sum soft IRQ event time until Ctrl-C:</dt> 
<dd># <b>softirqs</b></dd> 
<dt>Show the number of soft irq events:</dt> 
<dd># <b>softirqs -C</b></dd> 
<dt>Show soft IRQ event time as histograms:</dt> 
<dd># <b>softirqs -d</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>softirqs 1 10</b></dd> 
<dt>1 second summaries, printed in nanoseconds, with timestamps:</dt> 
<dd># <b>softirqs -NT 1</b></dd> 
<dt>Sum soft IRQ event time on CPU 1 until Ctrl-C:</dt> 
<dd># <b>softirqs -c 1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>SOFTIRQ</dt> 
<dd>The kernel function name that performs the soft IRQ action.</dd> 
<dt>TOTAL_usecs</dt> 
<dd>Total time spent in this soft IRQ function in microseconds.</dd> 
<dt>TOTAL_nsecs</dt> 
<dd>Total time spent in this soft IRQ function in nanoseconds.</dd> 
<dt>usecs</dt> 
<dd>Range of microseconds for this bucket.</dd> 
<dt>nsecs</dt> 
<dd>Range of nanoseconds for this bucket.</dd> 
<dt>count</dt> 
<dd>Number of soft IRQs in this time range.</dd> 
<dt>distribution</dt> 
<dd>ASCII representation of the distribution (the count column).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of interrupts be very high (&gt;1M/sec), this is a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads, but could become noticeable for heavy workloads. Measure in a test environment before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHORS</h2>
<p>Brendan Gregg, Sasha Goldshtein, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>hardirqs(8)</p>
