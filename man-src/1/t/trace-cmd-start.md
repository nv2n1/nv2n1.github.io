---

title: "trace-cmd-start(1)"
name: "trace-cmd-start"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-start/"
description: "trace-cmd-start – start the Ftrace Linux kernel tracer without recording"
---

<p>trace-cmd-start – start the Ftrace Linux kernel tracer without recording</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd start [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) start enables all the Ftrace tracing the same way <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1) does. The difference is that it does not run threads to create a trace.dat file. This is useful just to enable Ftrace and you are only interested in the trace after some event has occurred and the trace is stopped. Then the trace can be read straight from the Ftrace pseudo file system or can be extracted with <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1).</p> <h2>OPTIONS</h2>
<p>The options are the same as <i><a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1)</i>, except that it does not take options specific to recording (<b>-s</b>, <b>-o</b>, <b>-N</b>, and <b>-t</b>).</p>
<p><b>--fork</b></p>
<p>This option is only available for trace-cmd start. It tells trace-cmd to not wait for the process to finish before returning. With this option, trace-cmd start will return right after it forks the process on the command line. This option only has an effect if trace-cmd start also executes a command.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
