---
title: "setuids.bt(8)"
name: "setuids-bt"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setuids-bt/"
description: "setuids.bt – Trace setuid family of syscalls. Uses bpftrace/eBPF."
---

<p>setuids.bt – Trace setuid family of syscalls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>setuids.bt</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces privilege escalation via setuid syscalls, and can be used for debugging, whitelist creation, and intrusion detection.</p>
<p>It works by tracing the <a href="/docs/linux/man/2-setuid/">setuid</a>(2), <a href="/docs/linux/man/2-setfsuid/">setfsuid</a>(2), and retresuid(2) syscalls using the syscall tracepoints.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace setuid syscalls:</dt> 
<dd># <b>setuids.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>The calling process ID.</dd> 
<dt>COMM</dt> 
<dd>The calling process (thread) name.</dd> 
<dt>UID</dt> 
<dd>The UID of the caller.</dd> 
<dt>SYSCALL</dt> 
<dd>The syscall name.</dd> 
<dt>ARGS</dt> 
<dd>The arguments to the syscall</dd> 
<dt>(RET)</dt> 
<dd>The return value for the syscall: 0 == success, other numbers indicate an error code.</dd>
</dl> <h2>OVERHEAD</h2>
<p>setuid calls are expected to be low frequency (&lt;&lt; 100/s), so the overhead of this tool is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This tool originated from the book &quot;BPF Performance Tools&quot;, published by Addison Wesley (2019):</p>
<dl> 
 
<dd>http://www.brendangregg.com/bpf-performance-tools-book.html</dd>
</dl>
<p>See the book for more documentation on this tool.</p>
<p>This version is in the bpftrace repository:</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>capable.bt(8)</p>
