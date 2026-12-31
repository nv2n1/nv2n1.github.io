---

title: "trace-cmd-stat(1)"
name: "trace-cmd-stat"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-stat/"
description: "trace-cmd-stat – show the status of the tracing (ftrace) system"
---

<p>trace-cmd-stat – show the status of the tracing (ftrace) system</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd stat [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) stat displays the various status of the tracing (ftrace) system. The status that it shows is:</p>
<p><b>Instances:</b> List all configured ftrace instances.</p>
<p><b>Tracer:</b> if one of the tracers (like function_graph) is active. Otherwise nothing is displayed.</p>
<p><b>Events:</b> Lists the events that are enable.</p>
<p><b>Event filters:</b> Shows any filters that are set for any events</p>
<p><b>Function filters:</b> Shows any filters for the function tracers</p>
<p><b>Graph functions:</b> Shows any functions that the function graph tracer should graph</p>
<p><b>Buffers:</b> Shows the trace buffer size if they have been expanded. By default, tracing buffers are in a compressed format until they are used. If they are compressed, the buffer display will not be shown.</p>
<p><b>Trace clock:</b> If the tracing clock is anything other than the default &quot;local&quot; it will be displayed.</p>
<p><b>Trace CPU mask:</b> If not all available CPUs are in the tracing CPU mask, then the tracing CPU mask will be displayed.</p>
<p><b>Trace max latency:</b> Shows the value of the trace max latency if it is other than zero.</p>
<p><b>Kprobes:</b> Shows any kprobes that are defined for tracing.</p>
<p><b>Uprobes:</b> Shows any uprobes that are defined for tracing.</p>
<p><b>Error log:</b> Dump the content of ftrace error_log file.</p> <h2>OPTIONS</h2>
<p><b>-B</b> <i>buffer-name</i></p>
<p>Display the status of a given buffer instance. May be specified more than once to display the status of multiple instances.</p>
<p><b>-t</b></p>
<p>If <b>-B</b> is also specified, show the status of the top level tracing directory as well as the instance(s).</p>
<p><b>-o</b></p>
<p>Display the all the options along with their values. If they start with &quot;no&quot;, then the option is disabled.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
