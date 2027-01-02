---
title: "runqlen-bpfcc(8)"
name: "runqlen-bpfcc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runqlen-bpfcc/"
description: "runqlen – Scheduler run queue length as a histogram."
---

<p>runqlen – Scheduler run queue length as a histogram.</p> <h2>SYNOPSIS</h2>
<pre><code>runqlen [-h] [-T] [-O] [-C] [interval] [count]</code></pre><h2>DESCRIPTION</h2>
<p>This program summarizes scheduler queue length as a histogram, and can also show run queue occupancy. It works by sampling the run queue length on all CPUs at 99 Hertz.</p>
<p>This tool can be used to identify imbalances, eg, when processes are bound to CPUs causing queueing, or interrupt mappings causing the same.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-T</dt> 
<dd>Include timestamps on output.</dd> 
<dt>-O</dt> 
<dd>Report run queue occupancy.</dd> 
<dt>-C</dt> 
<dd>Report for each CPU.</dd> 
<dt>interval</dt> 
<dd>Output interval, in seconds.</dd> 
<dt>count</dt> 
<dd>Number of outputs.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize run queue length as a histogram:</dt> 
<dd># <b>runqlen</b></dd> 
<dt>Print 1 second summaries, 10 times:</dt> 
<dd># <b>runqlen 1 10</b></dd> 
<dt>Print output every second, with timestamps, and show each CPU separately:</dt> 
<dd># <b>runqlen -CT 1</b></dd> 
<dt>Print run queue occupancy every second:</dt> 
<dd># <b>runqlen -O 1</b></dd> 
<dt>Print run queue occupancy, with timestamps, for each CPU:</dt> 
<dd># <b>runqlen -COT 1</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>runqlen</dt> 
<dd>Scheduler run queue length: the number of threads (tasks) waiting to run, (excluding including the currently running task).</dd> 
<dt>count</dt> 
<dd>Number of samples at this queue length.</dd> 
<dt>distribution</dt> 
<dd>An ASCII bar chart to visualize the distribution (count column)</dd>
</dl> <h2>OVERHEAD</h2>
<p>This uses sampling at 99 Hertz (on all CPUs), and in-kernel summaries, which should make overhead negligible. This does not trace scheduler events, like runqlen does, which comes at a much higher overhead cost.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>runqlat(8), runqslower(8), <a href="/docs/linux/man/1-pidstat/">pidstat</a>(1)</p>
