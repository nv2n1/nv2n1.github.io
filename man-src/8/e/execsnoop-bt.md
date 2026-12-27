---
title: "execsnoop.bt(8)"
name: "execsnoop-bt"
section: "8"
letter: "e"
url: "/docs/linux/man/8-execsnoop-bt/"
description: "execsnoop.bt – Trace new processes via exec() syscalls. Uses bpftrace/eBPF."
---

<p>execsnoop.bt – Trace new processes via exec() syscalls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>execsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces when processes call exec() (execve()). It is handy for identifying new processes created via the usual fork()-&gt;exec() sequence. Note that the return value is not currently traced, so the exec() may have failed.</p>
<p>This tool is useful for debugging shell scripts, including application startup. It is also useful for identifying a type of performance issue: a flood of short-lived processes, that end quickly and aren't readily visible in <a href="/docs/linux/man/1-top/">top</a>(1).</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all new processes calling execve():</dt> 
<dd># <b>execsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the exec() call, in milliseconds since program start.</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>PPID</dt> 
<dd>Parent Process ID</dd> 
<dt>ARGS</dt> 
<dd>Process name and arguments (16 word maximum).</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the execve() tracepoint and prints output for each event. As the rate of this is generally expected to be low (&lt; 100/s), the overhead is also expected to be negligible. If you have an application that is spawning a high rate of new processes for a reason (large build process), this could cause a small amount of overhead: test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool provides more fields and options to customize the output.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop.bt(8)</p>
