---
title: "undump.bt(8)"
name: "undump-bt"
section: "8"
letter: "u"
url: "/docs/linux/man/8-undump-bt/"
description: "undump.bt – Catch UNIX domain socket packages. Uses bpftrace/eBPF."
---

<p>undump.bt – Catch UNIX domain socket packages. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>undump.bt</code></pre><h2>DESCRIPTION</h2>
<p>undump.bt tracked reception of UNIX domain sockets.</p>
<p>This program is also a basic example of bpftrace and kprobes.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace reception of UNIX domain sockets:</dt> 
<dd># <b>undump.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>A timestamp on the output, in &quot;HH:MM:SS&quot; format.</dd> 
<dt>COMM</dt> 
<dd>The process COMM.</dd> 
<dt>PID</dt> 
<dd>The process ID.</dd> 
<dt>SIZE</dt> 
<dd>The size of the received packet, in bytes.</dd> 
<dt>DATA</dt> 
<dd>Display received packets in hex or string.</dd>
</dl> <h2>OVERHEAD</h2>
<p>The overhead of this program mainly comes from the data packets received by the terminal output.</p> <h2>SOURCE</h2>
<p>This is from bpftrace.</p>
<dl> 
 
<dd>https://github.com/bpftrace/bpftrace</dd>
</dl>
<p>Also look in the bpftrace distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p>
<p>This is a bpftrace version of the bcc examples/tracing of the same name. The bcc tool may provide more options and customizations.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Rong Tao</p> <h2>SEE ALSO</h2>
<p>opensnoop.bt(8)</p>
