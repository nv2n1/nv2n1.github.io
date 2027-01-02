---
title: "syscount-bpfcc(8)"
name: "syscount-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syscount-bpfcc/"
description: "syscount – Summarize syscall counts and latencies."
---

<p>syscount – Summarize syscall counts and latencies.</p> <h2>SYNOPSIS</h2>
<pre><code>syscount [-h] [-p PID] [-t TID] [-c PPID] [-i INTERVAL] [-d DURATION] [-T TOP] [-x] [-e ERRNO] [-L] [-m] [-P] [-l] [--syscall SYSCALL]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces syscall entry and exit tracepoints and summarizes either the number of syscalls of each type, or the number of syscalls per process. It can also collect latency (invocation time) for each syscall or each process.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc. Linux 4.7+ is required to attach a BPF program to the raw_syscalls:sys_{enter,exit} tracepoints, used by this tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace only this process.</dd> 
<dt>-t TID</dt> 
<dd>Trace only this thread.</dd> 
<dt>-c PPID</dt> 
<dd>Trace only child of this pid.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print the summary at the specified interval (in seconds).</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace (in seconds).</dd> 
<dt>-T TOP</dt> 
<dd>Print only this many entries. Default: 10.</dd> 
<dt>-x</dt> 
<dd>Trace only failed syscalls (i.e., the return value from the syscall was &lt; 0).</dd> 
<dt>-e ERRNO</dt> 
<dd>Trace only syscalls that failed with that error (e.g. -e EPERM or -e 1).</dd> 
<dt>-m</dt> 
<dd>Display times in milliseconds. Default: microseconds.</dd> 
<dt>-P</dt> 
<dd>Summarize by process and not by syscall.</dd> 
<dt>-l</dt> 
<dd>List the syscalls recognized by the tool (hard-coded list). Syscalls beyond this list will still be displayed, as &quot;[unknown: nnn]&quot; where nnn is the syscall number.</dd> 
<dt>--syscall SYSCALL</dt> 
<dd>Trace this syscall only (use option -l to get all recognized syscalls).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize all syscalls by syscall:</dt> 
<dd># <b>syscount</b></dd> 
<dt>Summarize all syscalls by process:</dt> 
<dd># <b>syscount -P</b></dd> 
<dt>Summarize only failed syscalls:</dt> 
<dd># <b>syscount -x</b></dd> 
<dt>Summarize only syscalls that failed with EPERM:</dt> 
<dd># <b>syscount -e EPERM</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>syscount -p 181</b></dd> 
<dt>Summarize syscalls counts and latencies:</dt> 
<dd># <b>syscount -L</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>SYSCALL</dt> 
<dd>Syscall name, or &quot;[unknown: nnn]&quot; for syscalls that aren't recognized</dd> 
<dt>COUNT</dt> 
<dd>The number of events</dd> 
<dt>TIME</dt> 
<dd>The total elapsed time (in us or ms)</dd>
</dl> <h2>OVERHEAD</h2>
<p>For most applications, the overhead should be manageable if they perform 1000's or even 10,000's of syscalls per second. For higher rates, the overhead may become considerable. For example, tracing a loop of 4 million calls to geteuid(), slows it down by 1.85x when tracing only syscall counts, and slows it down by more than 5x when tracing syscall counts and latencies. However, this represents a rate of &gt;3.5 million syscalls per second, which should not be typical.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein, Rocky Xing</p> <h2>SEE ALSO</h2>
<p>funccount(8), ucalls(8), argdist(8), <a href="/docs/linux/man/8-trace/">trace</a>(8), funclatency(8)</p>
