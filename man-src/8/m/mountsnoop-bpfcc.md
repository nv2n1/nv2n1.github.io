---
title: "mountsnoop-bpfcc(8)"
name: "mountsnoop-bpfcc"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mountsnoop-bpfcc/"
description: "mountsnoop – Trace mount() and umount() syscalls. Uses Linux eBPF/bcc."
---

<p>mountsnoop – Trace mount() and umount() syscalls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>mountsnoop</code></pre><h2>DESCRIPTION</h2>
<p>mountsnoop traces the mount() and umount() syscalls, showing which processes are mounting and unmounting filesystems in what mount namespaces. This can be useful for troubleshooting system and container setup.</p>
<p>This works by tracing the kernel sys_mount() and sys_umount() functions using dynamic tracing, and will need updating to match any changes to this function.</p>
<p>This makes use of a Linux 4.8 feature (bpf_get_current_task()).</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>FIELDS</h2>
<dl> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>TID</dt> 
<dd>Thread ID</dd> 
<dt>MNT_NS</dt> 
<dd>Mount namespace inode number</dd> 
<dt>CALL</dt> 
<dd>System call, arguments, and return value</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces the kernel mount and umount functions and prints output for each event. As the rate of these calls is generally expected to be very low, the overhead is also expected to be negligible. If your system calls mount() and umount() at a high rate, then test and understand overhead before use.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Omar Sandoval</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-mount/">mount</a>(2) <a href="/docs/linux/man/2-umount/">umount</a>(2)</p>
