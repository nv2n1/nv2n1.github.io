---
title: "pythonflow-bpfcc(8)"
name: "pythonflow-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pythonflow-bpfcc/"
description: "uflow, javaflow, perlflow, phpflow, pythonflow, rubyflow, tclflow – Print a flow graph of method calls in high-level languages."
---

<p>uflow, javaflow, perlflow, phpflow, pythonflow, rubyflow, tclflow – Print a flow graph of method calls in high-level languages.</p> <h2>SYNOPSIS</h2>
<pre><code>javaflow [-h] [-M METHOD] [-C CLAZZ] [-v] pid
perlflow [-h] [-M METHOD] [-C CLAZZ] [-v] pid
phpflow [-h] [-M METHOD] [-C CLAZZ] [-v] pid
pythonflow [-h] [-M METHOD] [-C CLAZZ] [-v] pid
rubyflow [-h] [-M METHOD] [-C CLAZZ] [-v] pid
tclflow [-h] [-M METHOD] [-C CLAZZ] [-v] pid
uflow [-h] [-M METHOD] [-C CLAZZ] [-v] [-l {java,perl,php,python,ruby,tcl}] pid</code></pre><h2>DESCRIPTION</h2>
<p>uflow traces method calls and prints them in a flow graph that can facilitate debugging and diagnostics by following the program's execution (method flow).</p>
<p>This tool relies on USDT probes embedded in many high-level languages, such as Java, Perl, PHP, Python, Ruby, and Tcl. It requires a runtime instrumented with these probes, which in some cases requires building from source with a USDT-specific flag, such as &quot;--enable-dtrace&quot; or &quot;--with-dtrace&quot;. For Java processes, the startup flag &quot;-XX:+ExtendedDTraceProbes&quot; is required. For PHP processes, the environment variable USE_ZEND_DTRACE must be set to 1.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-M METHOD</dt> 
<dd>Print only method calls where the method name begins with this string.</dd> 
<dt>-C CLAZZ</dt> 
<dd>Print only method calls where the class name begins with this string. The class name interpretation strongly depends on the language. For example, in Java use &quot;package/subpackage/ClassName&quot; to refer to classes.</dd> 
<dt>-v</dt> 
<dd>Print the resulting BPF program, for debugging purposes.</dd> 
<dt>{java,perl,php,python,ruby,tcl}</dt> 
<dd>The language to trace.</dd> 
<dt>pid</dt> 
<dd>The process id to trace.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Follow method flow in a Ruby process:</dt> 
<dd># <b>uflow ruby 148</b></dd> 
<dt>Follow method flow in a Java process where the class name is java.lang.Thread:</dt> 
<dd># <b>uflow -C java/lang/Thread java 1802</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>CPU</dt> 
<dd>The CPU number on which the method was invoked. This is useful to easily see where the output skips to a different CPU.</dd> 
<dt>PID</dt> 
<dd>The process id.</dd> 
<dt>TID</dt> 
<dd>The thread id.</dd> 
<dt>TIME</dt> 
<dd>The duration of the method call.</dd> 
<dt>METHOD</dt> 
<dd>The method name.</dd>
</dl> <h2>OVERHEAD</h2>
<p>This tool has extremely high overhead because it prints every method call. For some scenarios, you might see lost samples in the output as the tool is unable to keep up with the rate of data coming from the kernel. Filtering by class or method prefix can help reduce the amount of data printed, but there is still a very high overhead in the collection mechanism. Do not use for performance- sensitive production scenarios, and always test first.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _example.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Sasha Goldshtein</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-trace/">trace</a>(8), ustat(8)</p>
