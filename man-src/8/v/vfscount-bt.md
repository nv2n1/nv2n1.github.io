---
title: "vfscount.bt(8)"
name: "vfscount-bt"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfscount-bt/"
description: "vfscount.bt – Count VFS calls (\"vfs_*\"). Uses bpftrace/eBPF."
---

<p>vfscount.bt – Count VFS calls (&quot;vfs_*&quot;). Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>vfscount.bt</code></pre><h2>DESCRIPTION</h2>
<p>This counts VFS calls. This can be useful for general workload characterization of these operations.</p>
<p>This works by tracing all kernel functions beginning with &quot;vfs_&quot; using dynamic tracing. This may match more functions than you are interested in measuring: Edit the script to customize which functions to trace.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count all VFS calls until Ctrl-C is hit:</dt> 
<dd># <b>vfscount.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>1st</dt> 
<dd>Kernel function name (in @[])</dd> 
<dt>2nd</dt> 
<dd>Number of calls while tracing</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel vfs functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of VFS operations can be very high (&gt;1M/sec), this is a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads. Measure in a test environment, and if overheads are an issue, edit the script to reduce the types of vfs functions traced (currently all beginning with &quot;vfs_&quot;).</p> <h2>SOURCE</h2>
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
<p>vfsstat.bt(8)</p>
