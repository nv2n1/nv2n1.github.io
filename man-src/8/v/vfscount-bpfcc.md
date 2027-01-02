---
title: "vfscount-bpfcc(8)"
name: "vfscount-bpfcc"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfscount-bpfcc/"
description: "vfscount – Count VFS calls (\"vfs_*\"). Uses Linux eBPF/bcc."
---

<p>vfscount – Count VFS calls (&quot;vfs_*&quot;). Uses Linux eBPF/bcc.</p> <h2>SYNOPSIS</h2>
<pre><code>vfscount [duration]</code></pre><h2>DESCRIPTION</h2>
<p>This counts VFS calls. This can be useful for general workload characterization of these operations.</p>
<p>This works by tracing all kernel functions beginning with &quot;vfs_&quot; using dynamic tracing. This may match more functions than you are interested in measuring: Edit the script to customize which functions to trace.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>duration</dt> 
<dd>duration of the trace in seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Count some VFS calls until Ctrl-C is hit:</dt> 
<dd># <b>vfscount</b></dd> 
<dt>Count some VFS calls in ten seconds</dt> 
<dd># <b>vfscount 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>ADDR</dt> 
<dd>Address of the instruction pointer that was traced (only useful if the FUNC column is suspicious and you would like to double check the translation).</dd> 
<dt>FUNC</dt> 
<dd>Kernel function name</dd> 
<dt>COUNT</dt> 
<dd>Number of calls while tracing</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces kernel vfs functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of VFS operations can be very high (&gt;1M/sec), this is a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads. Measure in a test environment, and if overheads are an issue, edit the script to reduce the types of vfs functions traced (currently all beginning with &quot;vfs_&quot;).</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>vfsstat(8)</p>
