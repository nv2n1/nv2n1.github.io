---
title: "filelife-bpfcc(8)"
name: "filelife-bpfcc"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filelife-bpfcc/"
description: "filelife – Trace the lifespan of short-lived files. Uses Linux eBPF/bcc."
---

<p>filelife – Trace the lifespan of short-lived files. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>filelife [-h] [-p PID]</code></pre><h2>DESCRIPTION</h2>
<p>This traces the creation and deletion of files, providing information on who deleted the file, the file age, and the file name. The intent is to provide information on short-lived files, for debugging or performance analysis.</p>
<p>This works by tracing the kernel vfs_create() and vfs_delete() functions (and maybe more, see the source) using dynamic tracing, and will need updating to match any changes to these functions.</p>
<p>This makes use of a Linux 4.4 feature (bpf_perf_event_output()); for kernels older than 4.4, see the version under tools/old, which uses an older mechanism.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all short-lived files, and print details:</dt> 
<dd># <b>filelife</b></dd> 
<dt>Trace all short-lived files created AND deleted by PID 181:</dt> 
<dd># <b>filelife -p 181</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the deletion.</dd> 
<dt>PID</dt> 
<dd>Process ID that deleted the file.</dd> 
<dt>COMM</dt> 
<dd>Process name for the PID.</dd> 
<dt>AGE(s)</dt> 
<dd>Age of the file, from creation to deletion, in seconds.</dd> 
<dt>FILE</dt> 
<dd>Filename.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel VFS file create and delete functions and prints output for each delete. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>opensnoop(1)</p>
