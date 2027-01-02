---
title: "exitsnoop-bpfcc(8)"
name: "exitsnoop-bpfcc"
section: "8"
letter: "e"
url: "/docs/linux/man/8-exitsnoop-bpfcc/"
description: "exitsnoop – Trace all process termination (exit, fatal signal). Uses Linux eBPF/bcc."
---

<p>exitsnoop – Trace all process termination (exit, fatal signal). Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>exitsnoop [-h] [-t] [--utc] [-x] [-p PID] [--label LABEL] [--per-thread]</code></pre><h2>DESCRIPTION</h2>
<p>exitsnoop traces process termination, showing the command name and reason for termination, either an exit or a fatal signal.</p>
<p>It catches processes of all users, processes in containers, as well as processes that become zombie.</p>
<p>This works by tracing the kernel sched_process_exit() function using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-t</dt> 
<dd>Include a timestamp column.</dd> 
<dt>--utc</dt> 
<dd>Include a timestamp column, use UTC timezone.</dd> 
<dt>-x</dt> 
<dd>Exclude successful exits, exit( 0 )</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd> 
<dt>--label LABEL</dt> 
<dd>Label each line with LABEL (default 'exit') in first column (2nd if timestamp is present).</dd> 
<dt>--per-thread</dt> 
<dd>Trace per thread termination</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all process termination</dt> 
<dd># <b>exitsnoop</b></dd> 
<dt>Trace all process termination, and include timestamps:</dt> 
<dd># <b>exitsnoop -t</b></dd> 
<dt>Exclude successful exits, only include non-zero exit codes and fatal signals:</dt> 
<dd># <b>exitsnoop -x</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>exitsnoop -p 181</b></dd> 
<dt>Label each output line with 'EXIT':</dt> 
<dd># <b>exitsnoop --label EXIT</b></dd> 
<dt>Trace per thread termination</dt> 
<dd># <b>exitsnoop --per-thread</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME-TZ</dt> 
<dd>Time of process termination HH:MM:SS.sss with milliseconds, where TZ is the local time zone, 'UTC' with --utc option.</dd> 
<dt>LABEL</dt> 
<dd>The optional label if --label option is used. This is useful with the -t option for timestamps when the output of several tracing tools is sorted into one combined output.</dd> 
<dt>PCOMM</dt> 
<dd>Process/command name.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>PPID</dt> 
<dd>The process ID of the process that will be notified of PID termination.</dd> 
<dt>TID</dt> 
<dd>Thread ID.</dd> 
<dt>EXIT_CODE</dt> 
<dd>The exit code for exit() or the signal number for a fatal signal.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel sched_process_exit() function and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. If you have an application that has a high rate of process termination, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Arturo Martin-de-Nicolas</p> <h2>SEE ALSO</h2>
<p>execsnoop(8)</p>
