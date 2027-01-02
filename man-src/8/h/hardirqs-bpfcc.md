---
title: "hardirqs-bpfcc(8)"
name: "hardirqs-bpfcc"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hardirqs-bpfcc/"
description: "hardirqs – Measure hard IRQ (hard interrupt) event time. Uses Linux eBPF/bcc."
---

<p>hardirqs – Measure hard IRQ (hard interrupt) event time. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>hardirqs [-h] [-T] [-N] [-C] [-d] [interval] [outputs]</code></pre><h2>DESCRIPTION</h2>
<p>This summarizes the time spent servicing hard IRQs (hard interrupts), and can show this time as either totals or histogram distributions. A system-wide summary of this time is shown by the %irq column of <a href="/docs/linux/man/1-mpstat/">mpstat</a>(1), and event counts (but not times) are shown by /proc/interrupts.</p>
<p>This tool uses the irq:irq_handler_entry and irq:irq_handler_exit kernel tracepoints, which is a stable tracing mechanism. BPF programs can attach to tracepoints from Linux 4.7 only. An older version of this tool is available in tools/old, and uses kprobes instead of tracepoints.</p>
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
<dd>Count events only.</dd> 
<dt>-d</dt> 
<dd>Show IRQ time distribution as histograms.</dd> 
<dt>-c CPU</dt> 
<dd>Trace on this CPU only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Sum hard IRQ event time until Ctrl-C:</dt> 
<dd># <b>hardirqs</b></dd> 
<dt>Show hard IRQ event time as histograms:</dt> 
<dd># <b>hardirqs -d</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>hardirqs 1 10</b></dd> 
<dt>1 second summaries, printed in nanoseconds, with timestamps:</dt> 
<dd># <b>hardirqs -NT 1</b></dd> 
<dt>Sum hard IRQ event time on CPU 1 until Ctrl-C:</dt> 
<dd># <b>hardirqs -c 1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>HARDIRQ</dt> 
<dd>The irq action name for this hard IRQ.</dd> 
<dt>TOTAL_usecs</dt> 
<dd>Total time spent in this hard IRQ in microseconds.</dd> 
<dt>TOTAL_nsecs</dt> 
<dd>Total time spent in this hard IRQ in nanoseconds.</dd> 
<dt>usecs</dt> 
<dd>Range of microseconds for this bucket.</dd> 
<dt>nsecs</dt> 
<dd>Range of nanoseconds for this bucket.</dd> 
<dt>count</dt> 
<dd>Number of hard IRQs in this time range.</dd> 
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
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Hengqi Chen, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>softirqs(8)</p>
