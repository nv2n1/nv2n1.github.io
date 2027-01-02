---
title: "oomkill-bpfcc(8)"
name: "oomkill-bpfcc"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oomkill-bpfcc/"
description: "oomkill – Trace oom_kill_process(). Uses Linux eBPF/bcc."
---

<p>oomkill – Trace oom_kill_process(). Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>oomkill</code></pre><h2>DESCRIPTION</h2>
<p>This traces the kernel out-of-memory killer, and prints basic details, including the system load averages at the time of the OOM kill. This can provide more context on the system state at the time: was it getting busier or steady, based on the load averages? This tool may also be useful to customize for investigations; for example, by adding other task_struct details at the time of OOM.</p>
<p>This program is also a basic example of eBPF/bcc.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace OOM kill events:</dt> 
<dd># <b>oomkill</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>Triggered by ...</dt> 
<dd>The process ID and process name of the task that was running when another task was OOM killed.</dd> 
<dt>OOM kill of ...</dt> 
<dd>The process ID and name of the target process that was OOM killed.</dd> 
<dt>loadavg</dt> 
<dd>Contents of /proc/loadavg. The first three numbers are 1, 5, and 15 minute load averages (where the average is an exponentially damped moving sum, and those numbers are constants in the equation); then there is the number of running tasks, a slash, and the total number of tasks; and then the last number is the last PID to be created.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>memleak(8)</p>
