---
title: "filegone-bpfcc(8)"
name: "filegone-bpfcc"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filegone-bpfcc/"
description: "filegone – Trace why file gone (deleted or renamed). Uses Linux eBPF/bcc."
---

<p>filegone – Trace why file gone (deleted or renamed). Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>filegone [-h] [-p PID]</code></pre><h2>DESCRIPTION</h2>
<p>This traces why file gone/vanished, providing information on who deleted or renamed the file.</p>
<p>This works by tracing the kernel vfs_unlink() , vfs_rmdir() , vfs_rename functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only (filtered in-kernel).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace all file gone events</dt> 
<dd># <b>filegone</b></dd> 
<dt>Trace file gone events caused by PID 181:</dt> 
<dd># <b>filegone -p 181</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TIME</dt> 
<dd>Time of the event.</dd> 
<dt>PID</dt> 
<dd>Process ID that renamed/deleted the file.</dd> 
<dt>COMM</dt> 
<dd>Process name for the PID.</dd> 
<dt>ACTION</dt> 
<dd>action on file: 'DELETE' or 'RENAME'</dd> 
<dt>FILE</dt> 
<dd>Filename.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel VFS file rename and delete functions and prints output for each event. As the rate of this is generally expected to be low (&lt; 1000/s), the overhead is also expected to be negligible. This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Curu Wong</p> <h2>SEE ALSO</h2>
<p>filelife(8)</p>
