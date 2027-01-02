---
title: "funccount-perf(8)"
name: "funccount-perf"
section: "8"
letter: "f"
url: "/docs/linux/man/8-funccount-perf/"
description: "funccount – count kernel function calls matching specified wildcards. Uses Linux ftrace."
---

<p>funccount – count kernel function calls matching specified wildcards. Uses Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>funccount [-hT] [-i secs] [-d secs] [-t top] funcstring</code></pre><h2>DESCRIPTION</h2>
<p>This tool is a quick way to determine which kernel functions are being called, and at what rate. It uses ftrace function profiling capabilities.</p>
<p>WARNING: This uses dynamic tracing of (what can be many) kernel functions, and could cause kernel panics or freezes. Test, and know what you are doing, before use.</p>
<p>Since this uses ftrace, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_FUNCTION_PROFILER, which you may already have enabled and available on recent kernels, and awk.</p> <h2>OPTIONS</h2>
<p>-d seconds Total duration of the trace.</p>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-i seconds</dt> 
<dd>Print an interval summary every so many seconds.</dd> 
<dt>-t top</dt> 
<dd>Print top number of entries only.</dd> 
<dt>-T</dt> 
<dd>Include timestamp on each summary.</dd> 
<dt>funcstring</dt> 
<dd>A function name to trace, which may include file glob style wildcards (&quot;*&quot;) at the beginning or ending of a string only. Eg, &quot;vfs*&quot; means match &quot;vfs&quot; followed by anything.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Count every kernel function beginning with &quot;bio_&quot;, until Ctrl-C is hit:</dt> 
<dd># <b>funccount 'bio_*'</b></dd> 
<dt>Count every &quot;tcp_*&quot; kernel function, and print a summary every one second, five in total:</dt> 
<dd># <b>funccount -i 1 -d 5 'tcp_*'</b></dd> 
<dt>Count every &quot;ext4*&quot; kernel function, and print the top 20 when Ctrl-C is hit:</dt> 
<dd># <b>funccount -t 20 'ext4*'</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>FUNC</dt> 
<dd>Kernel function name.</dd> 
<dt>COUNT</dt> 
<dd>Number of times this function was called during the tracing interval.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This uses the ftrace profiling framework, which does in-kernel counts, lowering the overhead (compared to tracing each event).</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection:</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>functrace(8)</p>
