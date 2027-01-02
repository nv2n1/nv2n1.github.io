---
title: "pythoncalls-bpfcc(8)"
name: "pythoncalls-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pythoncalls-bpfcc/"
description: "ucalls, javacalls, perlcalls, phpcalls, pythoncalls, rubycalls, tclcalls – Summarize method calls from high-level languages and Linux syscalls."
---

<p>ucalls, javacalls, perlcalls, phpcalls, pythoncalls, rubycalls, tclcalls – Summarize method calls from high-level languages and Linux syscalls.</p> <h2>SYNOPSIS</h2>
<pre><code>javacalls [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]
perlcalls [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]
phpcalls [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]
pythoncalls [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]
rubycalls [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]
tclcalls [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]
ucalls [-l {java,perl,php,python,ruby}] [-h] [-T TOP] [-L] [-S] [-v] [-m] pid [interval]</code></pre><h2>DESCRIPTION</h2>
<p>This tool summarizes method calls from high-level languages such as Java, Perl, PHP, Python, Ruby, and Tcl. It can also trace Linux system calls. Whenever a method is invoked, ucalls records the call count and optionally the method's execution time (latency) and displays a summary.</p>
<p>This uses in-kernel eBPF maps to store per process summaries for efficiency.</p>
<p>This tool relies on USDT probes embedded in many high-level languages, such as Java, Perl, PHP, Python, Ruby, and Tcl. It requires a runtime instrumented with these probes, which in some cases requires building from source with a USDT-specific flag, such as &quot;--enable-dtrace&quot; or &quot;--with-dtrace&quot;. For Java, method probes are not enabled by default, and can be turned on by running the Java process with the &quot;-XX:+ExtendedDTraceProbes&quot; flag. For PHP processes, the environment variable USE_ZEND_DTRACE must be set to 1.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-l {java,perl,php,python,ruby,tcl}</dt> 
<dd>The language to trace. If not provided, only syscalls are traced (when the -S option is used).</dd> 
<dt>-T TOP</dt> 
<dd>Print only the top methods by frequency or latency.</dd> 
<dt>-L</dt> 
<dd>Collect method invocation latency (duration).</dd> 
<dt>-S</dt> 
<dd>Collect Linux syscalls frequency and timing.</dd> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>-m</dt> 
<dd>Print times in milliseconds (the default is microseconds).</dd> 
<dt>pid</dt> 
<dd>The process id to trace.</dd> 
<dt>interval</dt> 
<dd>Print summary after this number of seconds and then exit. By default, wait for Ctrl+C to terminate.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace the top 10 Ruby method calls:</dt> 
<dd># <b>ucalls -T 10 -l ruby 1344</b></dd> 
<dt>Trace Python method calls and Linux syscalls including latency in milliseconds:</dt> 
<dd># <b>ucalls -l python -mL 2020</b></dd> 
<dt>Trace only syscalls and print a summary after 10 seconds:</dt> 
<dd># <b>ucalls -S 788 10</b></dd>
</dl> <h2>OVERHEAD</h2>
<p>Tracing individual method calls will produce a considerable overhead in all high-level languages. For languages with just-in-time compilation, such as Java, the overhead can be more considerable than for interpreted languages. On the other hand, syscall tracing will typically be tolerable for most processes, unless they have a very unusual rate of system calls.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p>ustat(8), argdist(8)</p>
