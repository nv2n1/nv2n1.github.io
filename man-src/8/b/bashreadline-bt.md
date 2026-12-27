---
title: "bashreadline.bt(8)"
name: "bashreadline-bt"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bashreadline-bt/"
description: "bashreadline.bt – Print bash commands system wide. Uses bpftrace/eBPF."
---

<p>bashreadline.bt – Print bash commands system wide. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>bashreadline.bt</code></pre><h2>DESCRIPTION</h2>
<p>bashreadline traces the return of the readline() function using uretprobes, to show the bash commands that were entered interactively, system wide. The entered command may fail: this is just showing what was entered.</p>
<p>This program is also a basic example of bpftrace and uretprobes.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace bash commands system wide:</dt> 
<dd># <b>bashreadline.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>A timestamp on the output, in &quot;HH:MM:SS&quot; format.</dd> 
<dt>PID</dt> 
<dd>The process ID for bash.</dd> 
<dt>COMMAND</dt> 
<dd>Entered command.</dd>
</dl> <h2>OVERHEAD</h2>
<p>As the rate of interactive bash commands is expected to be very low (&lt;&lt;100/s), the overhead of this program is expected to be negligible.</p> <h2>SOURCE</h2>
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
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop.bt(8)</p>
