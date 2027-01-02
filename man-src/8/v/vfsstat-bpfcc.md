---
title: "vfsstat-bpfcc(8)"
name: "vfsstat-bpfcc"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfsstat-bpfcc/"
description: "vfsstat – Statistics for some common VFS calls. Uses Linux eBPF/bcc."
---

<p>vfsstat – Statistics for some common VFS calls. Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>vfsstat [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>This traces some common VFS calls and prints per-second summaries. This can be useful for general workload characterization, and looking for patterns in operation usage over time.</p>
<p>This works by tracing some kernel vfs functions using dynamic tracing, and will need updating to match any changes to these functions. Edit the script to customize which functions are traced. Also see vfscount, which is more easily customized to trace multiple functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Print summaries each second:</dt> 
<dd># <b>vfsstat</b></dd> 
<dt>Print output every five seconds, three times:</dt> 
<dd># <b>vfsstat 5 3</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>READ/s</dt> 
<dd>Number of vfs_read() calls as a per-second average.</dd> 
<dt>WRITE/s</dt> 
<dd>Number of vfs_write() calls as a per-second average.</dd> 
<dt>CREATE/s</dt> 
<dd>Number of vfs_create() calls as a per-second average.</dd> 
<dt>OPEN/s</dt> 
<dd>Number of vfs_open() calls as a per-second average.</dd> 
<dt>FSYNC/s</dt> 
<dd>Number of vfs_fsync() calls as a per-second average.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces various kernel vfs functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of VFS operations can be very high (&gt;1M/sec), this is a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads. Measure in a test environment.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>vfscount(8)</p>
