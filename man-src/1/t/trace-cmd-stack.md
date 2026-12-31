---

title: "trace-cmd-stack(1)"
name: "trace-cmd-stack"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-stack/"
description: "trace-cmd-stack – read, enable or disable Ftrace Linux kernel stack tracing."
---

<p>trace-cmd-stack – read, enable or disable Ftrace Linux kernel stack tracing.</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd stack</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) stack enables the Ftrace stack tracer within the kernel. The stack tracer enables the function tracer and at each function call within the kernel, the stack is checked. When a new maximum usage stack is discovered, it is recorded.</p>
<p>When no option is used, the current stack is displayed.</p>
<p>To enable the stack tracer, use the option <b>--start</b>, and to disable the stack tracer, use the option <b>--stop</b>. The output will be the maximum stack found since the start was enabled.</p>
<p>Use <b>--reset</b> to reset the stack counter to zero.</p>
<p>User <b>--verbose</b>[=<i>level</i>] to set the log level. Supported log levels are &quot;none&quot;, &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
