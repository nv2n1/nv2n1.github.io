---
title: "pythonstat-bpfcc(8)"
name: "pythonstat-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pythonstat-bpfcc/"
description: "ustat, javastat, nodestat, perlstat, phpstat, pythonstat, rubystat, tclstat – Activity stats from high-level languages."
---

<p>ustat, javastat, nodestat, perlstat, phpstat, pythonstat, rubystat, tclstat – Activity stats from high-level languages.</p> <h2>SYNOPSIS</h2>
<pre><code>javastat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
nodestat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
perlstat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
phpstat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
pythonstat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
rubystat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
tclstat [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]
ustat [-l {java,node,perl,php,python,ruby,tcl}] [-C] [-S {cload,excp,gc,method,objnew,thread}] [-r MAXROWS] [-d] [interval [count]]</code></pre><h2>DESCRIPTION</h2>
<p>This is &quot;top&quot; for high-level language events, such as garbage collections, exceptions, thread creations, object allocations, method calls, and more. The events are aggregated for each process and printed in a top-like table, which can be sorted by various fields. Not all language runtimes provide the same set of details.</p>
<p>This uses in-kernel eBPF maps to store per process summaries for efficiency.</p>
<p>This tool relies on USDT probes embedded in many high-level languages, such as Java, Node, Perl, PHP, Python, Ruby, and Tcl. It requires a runtime instrumented with these probes, which in some cases requires building from source with a USDT-specific flag, such as &quot;--enable-dtrace&quot; or &quot;--with-dtrace&quot;. For Java, some probes are not enabled by default, and can be turned on by running the Java process with the &quot;-XX:+ExtendedDTraceProbes&quot; flag. For PHP processes, the environment variable USE_ZEND_DTRACE must be set to 1.</p>
<p>Newly-created processes will only be traced at the next interval. If you run this tool with a short interval (say, 1-5 seconds), this should be virtually unnoticeable. For longer intervals, you might miss processes that were started and terminated during the interval window.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l {java,node,perl,php,python,ruby,tcl}</dt> 
<dd>The language to trace. By default, all languages are traced.</dd> 
<dt>-C</dt> 
<dd>Do not clear the screen between updates.</dd> 
<dt>-S {cload,excp,gc,method,objnew,thread}</dt> 
<dd>Sort the output by the specified field.</dd> 
<dt>-r MAXROWS</dt> 
<dd>Do not print more than this number of rows.</dd> 
<dt>-d</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>interval</dt> 
<dd>Interval between updates, seconds.</dd> 
<dt>count</dt> 
<dd>Number of interval summaries.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize activity in high-level languages, 1 second refresh:</dt> 
<dd># <b>ustat</b></dd> 
<dt>Don't clear the screen, and top 8 rows only:</dt> 
<dd># <b>ustat -Cr 8</b></dd> 
<dt>5 second summaries, 10 times only:</dt> 
<dd># <b>ustat 5 10</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>loadavg</dt> 
<dd>The contents of /proc/loadavg</dd> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>CMDLINE</dt> 
<dd>Process command line (often the second and following arguments will give you a hint as to which application is being run.</dd> 
<dt>METHOD/s</dt> 
<dd>Count of method invocations during interval.</dd> 
<dt>GC/s</dt> 
<dd>Count of garbage collections during interval.</dd> 
<dt>OBJNEW/s</dt> 
<dd>Count of objects allocated during interval.</dd> 
<dt>CLOAD/s</dt> 
<dd>Count of classes loaded during interval.</dd> 
<dt>EXC/s</dt> 
<dd>Count of exceptions thrown during interval.</dd> 
<dt>THR/s</dt> 
<dd>Count of threads created during interval.</dd>
</dl> <h2>OVERHEAD</h2>
<p>When using this tool with high-frequency events, such as method calls, a very significant slow-down can be expected. However, many of the high-level languages covered by this tool already have a fairly high per-method invocation cost, especially when running in interpreted mode. For the lower-frequency events, such as garbage collections or thread creations, the overhead should not be significant. Specifically, when probing Java processes and not using the &quot;-XX:+ExtendedDTraceProbes&quot; flag, the most expensive probes are not emitted, and the overhead should be acceptable.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-trace/">trace</a>(8), argdist(8), tplist(8)</p>
