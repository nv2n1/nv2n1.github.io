---
title: "uftrace-dump(1)"
name: "uftrace-dump"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uftrace-dump/"
description: "uftrace-dump – Print raw tracing data in the data files"
---

<p>uftrace-dump – Print raw tracing data in the data files</p> <h2>SYNOPSIS</h2>
<pre><code>uftrace dump [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command shows raw tracing data recorded in the data file. The dump format can be configured by additional options such as –chrome, –flame-graph, or –graphviz.</p> <h2>DUMP OPTIONS</h2>
<dl> 
<dt>--chrome</dt> 
<dd>Show JSON style output as used by the Google Chrome tracing facility.</dd> 
<dt>--flame-graph</dt> 
<dd>Show FlameGraph style output viewable by modern web browsers (after processing by the FlameGraph tool).</dd> 
<dt>--graphviz</dt> 
<dd>Show DOT style output used by the graphviz toolkit.</dd> 
<dt>--mermaid</dt> 
<dd>Show graph as mermaid flowchart diagram. It can be rendered in the browser.</dd> 
<dt>--debug</dt> 
<dd>Show hex dump of data as well</dd> 
<dt>--sample-time=<i>TIME</i></dt> 
<dd>Apply sampling time when generating output for –flame-graph. By default, it tries to find a period from 1 usec to 1 sec where it keeps the total number of samples under 1 million (in a single-threaded program). You can override the sampling time with this option explicitly. Note that functions which ran less than the sampling time will be removed from the output and functions ran longer than the time will be shown as larger.</dd> 
<dt>--no-args</dt> 
<dd>Do not show function arguments and return value.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-F <i>FUNC</i>, --filter=<i>FUNC</i></dt> 
<dd>Set filter to trace selected functions and their children functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-N <i>FUNC</i>, --notrace=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions and their children functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-C <i>FUNC</i>, --caller-filter=<i>FUNC</i></dt> 
<dd>Set filter to trace callers of selected functions only. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>-T <i>TRG</i>, --trigger=<i>TRG</i></dt> 
<dd>Set trigger on selected functions. This option can be used more than once. See uftrace-replay(1) for an explanation of triggers.</dd> 
<dt>-D <i>DEPTH</i>, --depth=<i>DEPTH</i></dt> 
<dd>Set trace limit in nesting level.</dd> 
<dt>-t <i>TIME</i>, --time-filter=<i>TIME</i></dt> 
<dd>Do not show functions which run under the time threshold. If some functions explicitly have the `trace' trigger applied, those are always traced regardless of execution time.</dd> 
<dt>-Z <i>SIZE</i>, --size-filter=<i>SIZE</i></dt> 
<dd>Do not show functions smaller than SIZE bytes.</dd> 
<dt>-L <i>LOCATION</i>, --loc-filter=<i>LOCATION</i></dt> 
<dd>Set filter to trace selected source locations. This option can be used more than once.</dd> 
<dt>--no-libcall</dt> 
<dd>Do not show library calls.</dd> 
<dt>--no-event</dt> 
<dd>Do not show any events. Implies --no-sched.</dd> 
<dt>--no-sched</dt> 
<dd>Do not show schedule events.</dd> 
<dt>--match=<i>TYPE</i></dt> 
<dd>Use pattern match using TYPE. Possible types are regex and glob. Default is regex.</dd> 
<dt>--with-syms=<i>DIR</i></dt> 
<dd>Read symbol data from the .sym files in <i>DIR</i> directory instead of the binary. This can be useful to deal with stripped binaries. The file name of the main binary should be the same when saved and used.</dd>
</dl> <h2>COMMON ANALYSIS OPTIONS</h2>
<dl> 
<dt>-H <i>FUNC</i>, --hide=<i>FUNC</i></dt> 
<dd>Set filter not to trace selected functions. It doesn’t affect their subtrees, but hides only the given functions. This option can be used more than once. See uftrace-replay(1) for an explanation of filters.</dd> 
<dt>--kernel-full</dt> 
<dd>Show all kernel functions called outside of user functions. This option is only meaningful when used with --chrome, --flame-graph or --graphviz options.</dd> 
<dt>--kernel-only</dt> 
<dd>Dump kernel functions only without user functions.</dd> 
<dt>--event-full</dt> 
<dd>Show all (user) events outside of user functions. This option is only meaningful when used with --chrome, --flame-graph or --graphviz options.</dd> 
<dt>--tid=<i>TID</i>[,<i>TID</i>,...]</dt> 
<dd>Only print functions called by the given tasks. To see the list of tasks in the data file, you can use uftrace report --task or uftrace info. This option can also be used more than once.</dd> 
<dt>--demangle=<i>TYPE</i></dt> 
<dd>Use demangled C++ symbol names for filters, triggers, arguments and/or return values. Possible values are “full”, “simple” and “no”. Default is “simple” which ignores function arguments and template parameters.</dd> 
<dt>-r <i>RANGE</i>, --time-range=<i>RANGE</i></dt> 
<dd>Only show functions executed within the time RANGE. The RANGE can be &lt;start&gt;~&lt;stop&gt; (separated by “~”) and one of &lt;start&gt; and &lt;stop&gt; can be omitted. The &lt;start&gt; and &lt;stop&gt; are timestamp or elapsed time if they have &lt;time_unit&gt; postfix, for example `100us'. The timestamp or elapsed time can be shown with -f time or -f elapsed option respectively in uftrace replay(1).</dd>
</dl> <h2>EXAMPLE</h2>
<p>This command dumps data like below:</p>
<dl> 
 
<dd> <pre>$ uftrace record abc
$ uftrace dump
uftrace file header: magic         = 4674726163652100
uftrace file header: version       = 4
uftrace file header: header size   = 40
uftrace file header: endian        = 1 (little)
uftrace file header: class         = 2 (64 bit)
uftrace file header: features      = 0x63 (PLTHOOK | TASK_SESSION | SYM_REL_ADDR | MAX_STACK)
uftrace file header: info          = 0x3ff
reading 23043.dat
105430.415350255  23043: [entry] __monstartup(4004d0) depth: 0
105430.415351178  23043: [exit ] __monstartup(4004d0) depth: 0
105430.415351932  23043: [entry] __cxa_atexit(4004f0) depth: 0
105430.415352687  23043: [exit ] __cxa_atexit(4004f0) depth: 0
105430.415353833  23043: [entry] main(400512) depth: 0
105430.415353992  23043: [entry] a(4006b2) depth: 1
105430.415354112  23043: [entry] b(4006a0) depth: 2
105430.415354230  23043: [entry] c(400686) depth: 3
105430.415354425  23043: [entry] getpid(4004b0) depth: 4
105430.415355035  23043: [exit ] getpid(4004b0) depth: 4
105430.415355549  23043: [exit ] c(400686) depth: 3
105430.415355761  23043: [exit ] b(4006a0) depth: 2
105430.415355943  23043: [exit ] a(4006b2) depth: 1
105430.415356109  23043: [exit ] main(400512) depth: 0
$ uftrace dump --chrome -F main
{&quot;traceEvents&quot;:[
{&quot;ts&quot;:105430415353,&quot;ph&quot;:&quot;B&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;main&quot;},
{&quot;ts&quot;:105430415353,&quot;ph&quot;:&quot;B&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;a&quot;},
{&quot;ts&quot;:105430415354,&quot;ph&quot;:&quot;B&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;b&quot;},
{&quot;ts&quot;:105430415354,&quot;ph&quot;:&quot;B&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;c&quot;},
{&quot;ts&quot;:105430415354,&quot;ph&quot;:&quot;B&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;getpid&quot;},
{&quot;ts&quot;:105430415355,&quot;ph&quot;:&quot;E&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;getpid&quot;},
{&quot;ts&quot;:105430415355,&quot;ph&quot;:&quot;E&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;c&quot;},
{&quot;ts&quot;:105430415355,&quot;ph&quot;:&quot;E&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;b&quot;},
{&quot;ts&quot;:105430415355,&quot;ph&quot;:&quot;E&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;a&quot;},
{&quot;ts&quot;:105430415356,&quot;ph&quot;:&quot;E&quot;,&quot;pid&quot;:23043,&quot;name&quot;:&quot;main&quot;}
], &quot;metadata&quot;: {
&quot;command_line&quot;:&quot;uftrace record abc &quot;,
&quot;recorded_time&quot;:&quot;Tue May 24 19:44:54 2016&quot;
} }
$ uftrace dump --flame-graph --sample-time 1us
main 1
main;a;b;c 1
$ uftrace dump --graphviz
\# command_line &quot;uftrace record tests/t-abc&quot;
digraph &quot;/home/m/git/uftrace/tests/t-abc&quot; {
        \# Attributes
        splines=ortho;
        concentrate=true;
        node [shape=&quot;rect&quot;,fontsize=&quot;7&quot;,style=&quot;filled&quot;];
        edge [fontsize=&quot;7&quot;];
        \# Elements
        main[xlabel = &quot;Calls : 1&quot;]
        main-&gt;a[xlabel = &quot;Calls : 1&quot;]
        a-&gt;b[xlabel = &quot;Calls : 1&quot;]
        b-&gt;c[xlabel = &quot;Calls : 1&quot;]
        c-&gt;getpid[xlabel = &quot;Calls : 1&quot;]
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>uftrace(1), uftrace-record(1), uftrace-replay(1)</p> <h2>AUTHORS</h2>
<p>Namhyung Kim <a href="mailto:namhyung@gmail.com">namhyung@gmail.com</a>.</p>
