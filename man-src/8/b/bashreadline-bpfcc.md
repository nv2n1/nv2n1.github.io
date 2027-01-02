---
title: "bashreadline-bpfcc(8)"
name: "bashreadline-bpfcc"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bashreadline-bpfcc/"
description: "bashreadline – Print entered bash commands system wide. Uses Linux eBPF/bcc."
---

<p>bashreadline – Print entered bash commands system wide. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>bashreadline [-h] [-s SHARED]</code></pre><h2>DESCRIPTION</h2>
<p>bashreadline traces the return of the readline() function using uprobes, to show the bash commands that were entered interactively, system wide. The entered command may fail: this is just showing what was entered.</p>
<p>This program is also a basic example of eBPF/bcc and uprobes.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-s</dt> 
<dd>Specify the location of libreadline.so shared library when you failed to run the script directly with error: &quot;Exception: could not determine address of symbol ´readline´&quot;. Default value is /lib/libreadline.so.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace bash commands system wide:</dt> 
<dd># <b>bashreadline</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the command (HH:MM:SS).</dd> 
<dt>PID</dt> 
<dd>Process ID of the bash shell.</dd> 
<dt>COMMAND</dt> 
<dd>Entered command.</dd>
</dl> <h2>OVERHEAD</h2>
<p>As the rate of interactive bash commands is expected to be very low (&lt;&lt;100/s), the overhead of this program is expected to be negligible.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop(8)</p>
