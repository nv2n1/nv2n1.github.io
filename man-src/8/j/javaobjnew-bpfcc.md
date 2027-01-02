---
title: "javaobjnew-bpfcc(8)"
name: "javaobjnew-bpfcc"
section: "8"
letter: "j"
url: "/docs/linux/man/8-javaobjnew-bpfcc/"
description: "uobjnew, cobjnew, javaobjnew, rubyobjnew, tclobjnew – Summarize object allocations in high-level languages."
---

<p>uobjnew, cobjnew, javaobjnew, rubyobjnew, tclobjnew – Summarize object allocations in high-level languages.</p> <h2>SYNOPSIS</h2>
<pre><code>cobjnew [-h] [-C TOP_COUNT] [-S TOP_SIZE] [-v] pid [interval]
javaobjnew [-h] [-C TOP_COUNT] [-S TOP_SIZE] [-v] pid [interval]
rubyobjnew [-h] [-C TOP_COUNT] [-S TOP_SIZE] [-v] pid [interval]
tclobjnew [-h] [-C TOP_COUNT] [-S TOP_SIZE] [-v] pid [interval]
uobjnew [-h] [-C TOP_COUNT] [-S TOP_SIZE] [-v] [-l {c,java,ruby,tcl}] pid [interval]</code></pre><h2>DESCRIPTION</h2>
<p>uobjnew traces object allocations in high-level languages (including &quot;malloc&quot;) and prints summaries of the most frequently allocated types by number of objects or number of bytes.</p>
<p>This tool relies on USDT probes embedded in many high-level languages, such as C, Java, Ruby, and Tcl. It requires a runtime instrumented with these probes, which in some cases requires building from source with a USDT-specific flag, such as &quot;--enable-dtrace&quot; or &quot;--with-dtrace&quot;. For Java, the Java process must be started with the &quot;-XX:+ExtendedDTraceProbes&quot; flag.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C TOP_COUNT</dt> 
<dd>Print the top object types sorted by number of instances.</dd> 
<dt>-S TOP_SIZE</dt> 
<dd>Print the top object types sorted by size.</dd> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>{c,java,ruby,tcl}</dt> 
<dd>The language to trace.</dd> 
<dt>pid</dt> 
<dd>The process id to trace.</dd> 
<dt>interval</dt> 
<dd>Wait this many seconds and then print the summary and exit. By default, wait for Ctrl+C to exit.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace object allocations in a Ruby process:</dt> 
<dd># <b>uobjnew ruby 148</b></dd> 
<dt>Trace object allocations from &quot;malloc&quot; and print the top 10 by total size:</dt> 
<dd># <b>uobjnew -S 10 c 1788</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>TYPE</dt> 
<dd>The object type being allocated. For C (malloc), this is the block size.</dd> 
<dt>ALLOCS</dt> 
<dd>The number of objects allocated.</dd> 
<dt>BYTES</dt> 
<dd>The number of bytes allocated.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Object allocation events are quite frequent, and therefore the overhead from running this tool can be considerable. Use with caution and make sure to test before using in a production environment. Nonetheless, even thousands of allocations per second will likely produce a reasonable overhead when investigating a problem.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>ustat(8), ugc(8), memleak(8)</p>
