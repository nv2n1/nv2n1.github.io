---

title: "trace-cmd-extract(1)"
name: "trace-cmd-extract"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-extract/"
description: "trace-cmd-extract – extract out the data from the Ftrace Linux tracer."
---

<p>trace-cmd-extract – extract out the data from the Ftrace Linux tracer.</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd extract [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) extract is usually used after <i><a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1)</i> and <i><a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1)</i>. It can be used after the Ftrace tracer has been started manually through the Ftrace pseudo file system.</p>
<p>The extract command creates a trace.dat file that can be used by <i><a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1)</i> to read from. It reads the kernel internal ring buffer to produce the trace.dat file.</p> <h2>OPTIONS</h2>
<p><b>-p</b> <i>plugin</i></p>
<p>Although <b>extract</b> does not start any traces, some of the plugins require just reading the output in ASCII format. These are the latency tracers, since the latency tracers have a separate internal buffer. The plugin option is therefore only necessary for the <i>wakeup</i>, <i>wakeup-rt</i>, <i>irqsoff</i>, <i>preemptoff</i> and <i>preemptirqsoff</i> plugins.</p> <pre>With out this option, the extract command will extract from the internal
Ftrace buffers.</pre> <p><b>-O</b> <i>option</i></p>
<p>If a latency tracer is being extracted, and the <b>-p</b> option is used, then there are some Ftrace options that can change the format. This will update those options before extracting. To see the list of options see <i>trace-cmd-list</i>. To enable an option, write its name, to disable the option append the characters <i>no</i> to it. For example: <i>noprint-parent</i> will disable the <i>print-parent</i> option that prints the parent function in printing a function event.</p>
<p><b>-o</b> <i>outputfile</i></p>
<p>By default, the extract command will create a <i>trace.dat</i> file. This option will change where the file is written to.</p>
<p><b>-s</b></p>
<p>Extract from the snapshot buffer (if the kernel supports it).</p>
<p><b>--date</b></p>
<p>This is the same as the <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1) --date option, but it does cause the extract routine to disable all tracing. That is, the end of the extract will perform something similar to <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1).</p>
<p><b>-B</b> <i>buffer-name</i></p>
<p>If the kernel supports multiple buffers, this will extract the trace for only the given buffer. It does not affect any other buffer. This may be used multiple times to specify different buffers. When this option is used, the top level instance will not be extracted unless <b>-t</b> is given.</p>
<p><b>-a</b></p>
<p>Extract all existing buffer instances. When this option is used, the top level instance will not be extracted unless <b>-t</b> is given.</p>
<p><b>-t</b></p>
<p>Extracts the top level instance buffer. Without the <b>-B</b> or <b>-a</b> option this is the same as the default. But if <b>-B</b> or <b>-a</b> is used, this is required if the top level instance buffer should also be extracted.</p>
<p><b>--verbose</b>[=<i>level</i>]</p>
<p>Set the log level. Supported log levels are &quot;none&quot;, &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <pre>Example: enable all critical, error and warning logs</pre>  <pre>trace-cmd extract --verbose=warning</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
