---
title: "numasched-bpfcc(8)"
name: "numasched-bpfcc"
section: "8"
letter: "n"
url: "/docs/linux/man/8-numasched-bpfcc/"
description: "numasched – Tracing task switch NUMA. Uses bcc/eBPF."
---

<p>numasched – Tracing task switch NUMA. Uses bcc/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>numasched</code></pre><h2>DESCRIPTION</h2>
<p>numasched tracked task switch of NUMA.</p>
<p>This program is also a basic example of bcc and tracepoint.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-p, --pid PID</dt> 
<dd>Trace this PID only.</dd> 
<dt>-t, --tid TID</dt> 
<dd>Trace this TID only.</dd> 
<dt>-c, --comm COMM</dt> 
<dd>Trace this COMM only.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Tracing task switch NUMA:</dt> 
<dd># <b>numasched</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>numasched -p 181</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>A timestamp on the output, in &quot;HH:MM:SS&quot; format.</dd> 
<dt>PID</dt> 
<dd>The process ID.</dd> 
<dt>TID</dt> 
<dd>The thread ID.</dd> 
<dt>SRC_NID</dt> 
<dd>Source NUMA ID.</dd> 
<dt>DST_NID</dt> 
<dd>Target NUMA ID.</dd> 
<dt>COMM</dt> 
<dd>The process COMM.</dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Rong Tao &lt;rongtao@cestc.cn&gt;</p> <h2>SEE ALSO</h2>
<p>opensnoop(8)</p>
