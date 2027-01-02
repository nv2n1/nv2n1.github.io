---
title: "pythongc-bpfcc(8)"
name: "pythongc-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pythongc-bpfcc/"
description: "ugc, javagc, nodegc, pythongc, rubygc – Trace garbage collection events in high-level languages."
---

<p>ugc, javagc, nodegc, pythongc, rubygc – Trace garbage collection events in high-level languages.</p> <h2>SYNOPSIS</h2>
<pre><code>javagc [-h] [-v] [-m] [-M MINIMUM] [-F FILTER] pid
nodegc [-h] [-v] [-m] [-M MINIMUM] [-F FILTER] pid
pythongc [-h] [-v] [-m] [-M MINIMUM] [-F FILTER] pid
rubygc [-h] [-v] [-m] [-M MINIMUM] [-F FILTER] pid
ugc [-h] [-v] [-m] [-M MINIMUM] [-F FILTER] [-l {java,node,python,ruby}] pid</code></pre><h2>DESCRIPTION</h2>
<p>This traces garbage collection events as they occur, including their duration and any additional information (such as generation collected or type of GC) provided by the respective language's runtime.</p>
<p>This tool relies on USDT probes embedded in many high-level languages, such as Java, Node, Python, and Ruby. It requires a runtime instrumented with these probes, which in some cases requires building from source with a USDT-specific flag, such as &quot;--enable-dtrace&quot; or &quot;--with-dtrace&quot;.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>-m</dt> 
<dd>Print times in milliseconds. The default is microseconds.</dd> 
<dt>-M MINIMUM</dt> 
<dd>Display only collections that are longer than this threshold. The value is given in milliseconds. The default is to display all collections.</dd> 
<dt>-F FILTER</dt> 
<dd>Display only collections whose textual description matches (contains) this string. The default is to display all collections. Note that the filtering here is performed in user-space, and not as part of the BPF program. This means that if you have thousands of collection events, specifying this filter will not reduce the amount of data that has to be transferred from the BPF program to the user-space script.</dd> 
<dt>{java,node,python,ruby}</dt> 
<dd>The language to trace.</dd> 
<dt>pid</dt> 
<dd>The process id to trace.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace garbage collections in a specific Node process:</dt> 
<dd># <b>ugc node 148</b></dd> 
<dt>Trace garbage collections in a specific Java process, and print GC times in</dt> 
<dd>milliseconds: # <b>ugc -m java 6004</b></dd> 
<dt>Trace garbage collections in a specific Java process, and display them only if</dt> 
<dd>they are longer than 10ms and have the string &quot;Tenured&quot; in their detailed description: # <b>ugc -M 10 -F Tenured java 6004</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>START</dt> 
<dd>The start time of the GC, in seconds from the beginning of the trace.</dd> 
<dt>TIME</dt> 
<dd>The duration of the garbage collection event.</dd> 
<dt>DESCRIPTION</dt> 
<dd>The runtime-provided description of this garbage collection event.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Garbage collection events, even if frequent, should not produce a considerable overhead when traced because they are still not very common. Even hundreds of GCs per second (which is a very high rate) will still produce a fairly negligible overhead.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-trace/">trace</a>(8), ustat(8), uobjnew(8)</p>
