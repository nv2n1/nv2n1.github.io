---
title: "killsnoop.bt(8)"
name: "killsnoop-bt"
section: "8"
letter: "k"
url: "/docs/linux/man/8-killsnoop-bt/"
description: "killsnoop.bt – Trace signals issued by the kill(),tkill(),tgkill() syscall. Uses bpftrace/eBPF."
---

<p>killsnoop.bt – Trace signals issued by the kill(),tkill(),tgkill() syscall. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>killsnoop.bt</code></pre><h2>DESCRIPTION</h2>
<p>killsnoop traces the kill(),tkill(),tgkill() syscall, to show signals sent via this method. This may be useful to troubleshoot failing applications, where an unknown mechanism is sending signals.</p>
<p>This works by tracing the kill(),tkill(),tgkill() syscall tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all kill(),tkill(),tgkill() syscalls:</dt> 
<dd># <b>killsnoop.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the kill call.</dd> 
<dt>PID</dt> 
<dd>Source process ID</dd> 
<dt>COMM</dt> 
<dd>Source process name</dd> 
<dt>SIG</dt> 
<dd>Signal number or name. See <a href="/docs/linux/man/7-signal/">signal</a>(7).</dd> 
<dt>TPID</dt> 
<dd>Target process ID</dd> 
<dt>RESULT</dt> 
<dd>Result. 0 == success, a negative value (of the error code) for failure.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel kill function and prints output for each event. As the rate of this is generally expected to be low (&lt; 100/s), the overhead is also expected to be negligible. If you have an application that is calling a very high rate of kill()|tkill()|tgkill()s for some reason, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc tool of the same name. The bcc tool may provide more options and customizations.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg, Rong Tao</p> <h2>SEE ALSO</h2>
<p>opensnoop.bt(8)</p>
