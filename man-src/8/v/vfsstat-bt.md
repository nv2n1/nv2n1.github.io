---
title: "vfsstat.bt(8)"
name: "vfsstat-bt"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfsstat-bt/"
description: "vfsstat.bt – Count key VFS calls. Uses bpftrace/eBPF."
---

<p>vfsstat.bt – Count key VFS calls. Uses bpftrace/eBPF.</p> <h2>SYNOPSIS</h2>
<pre><code>vfsstat.bt</code></pre><h2>DESCRIPTION</h2>
<p>This traces some common VFS calls and prints per-second summaries. This can be useful for general workload characterization, and looking for patterns in operation usage over time.</p>
<p>This works by tracing some kernel vfs functions using dynamic tracing, and will need updating to match any changes to these functions. Edit the script to customize which functions are traced. Also see vfscount, which is more easily customized to trace multiple functions.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bpftrace.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Count some VFS calls, printing per-second summaries until Ctrl-C is hit:</dt> 
<dd># <b>vfsstat.bt</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>HH:MM:SS</dt> 
<dd>Each output summary is prefixed by the time of printing in &quot;HH:MM:SS&quot; format.</dd> 
<dt>1st</dt> 
<dd>Kernel function name (in @[])</dd> 
<dt>2nd</dt> 
<dd>Number of calls while tracing</dd>
</dl> <h2>OVERHEAD</h2>
<p>This traces various kernel vfs functions and maintains in-kernel counts, which are asynchronously copied to user-space. While the rate of VFS operations can be very high (&gt;1M/sec), this is a relatively efficient way to trace these events, and so the overhead is expected to be small for normal workloads. Measure in a test environment.</p> <h2>SOURCE</h2>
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
<p>vfscount.bt(8)</p>
