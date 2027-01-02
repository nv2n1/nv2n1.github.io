---
title: "killsnoop-bpfcc(8)"
name: "killsnoop-bpfcc"
section: "8"
letter: "k"
url: "/docs/linux/man/8-killsnoop-bpfcc/"
description: "killsnoop – Trace signals issued by the kill() syscall. Uses Linux eBPF/bcc."
---

<p>killsnoop – Trace signals issued by the kill() syscall. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>killsnoop [-h] [-x] [-p PID] [-T PID] [-s SIGNAL]</code></pre><h2>DESCRIPTION</h2>
<p>killsnoop traces the kill() syscall, to show signals sent via this method. This may be useful to troubleshoot failing applications, where an unknown mechanism is sending signals.</p>
<p>This works by tracing the kernel sys_kill() function using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-x</dt> 
<dd>Only print failed kill() syscalls.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only which is the sender of signal (filtered in-kernel).</dd> 
<dt>-T PID</dt> 
<dd>Trace this target process ID only which is the receiver of signal (filtered in-kernel).</dd> 
<dt>-s SIGNAL</dt> 
<dd>Trace this signal only (filtered in-kernel).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all kill() syscalls:</dt> 
<dd># <b>killsnoop</b></dd> 
<dt>Trace only kill() syscalls that failed:</dt> 
<dd># <b>killsnoop -x</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>killsnoop -p 181</b></dd> 
<dt>Trace target PID 189 only:</dt> 
<dd># <b>killsnoop -T 189</b></dd> 
<dt>Trace signal 9 only:</dt> 
<dd># <b>killsnoop -s 9</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the kill call.</dd> 
<dt>PID</dt> 
<dd>Source process ID</dd> 
<dt>COMM</dt> 
<dd>Source process name</dd> 
<dt>SIG</dt> 
<dd>Signal number. See <a href="/docs/linux/man/7-signal/">signal</a>(7).</dd> 
<dt>TPID</dt> 
<dd>Target process ID</dd> 
<dt>RES</dt> 
<dd>Result. 0 == success, a negative value (of the error code) for failure.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel kill function and prints output for each event. As the rate of this is generally expected to be low (&lt; 100/s), the overhead is also expected to be negligible. If you have an application that is calling a very high rate of kill()s for some reason, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop(8), funccount(8)</p>
