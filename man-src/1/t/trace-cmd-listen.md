---

title: "trace-cmd-listen(1)"
name: "trace-cmd-listen"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-listen/"
description: "trace-cmd-listen – listen for incoming connection to record tracing."
---

<p>trace-cmd-listen – listen for incoming connection to record tracing.</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd listen -p port [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) listen sets up a port to listen to waiting for connections from other hosts that run <i><a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1)</i> with the <b>-N</b> option. When a connection is made, and the remote host sends data, it will create a file called <i>trace.HOST:PORT.dat</i>. Where HOST is the name of the remote host, and PORT is the port that the remote host used to connect with.</p> <h2>OPTIONS</h2>
<p><b>-p</b> <i>port</i></p>
<p>This option will specify the port to listen to.</p>
<p><b>-D</b></p>
<p>This options causes trace-cmd listen to go into a daemon mode and run in the background.</p>
<p><b>-V</b></p>
<p>Listen on a vsocket instead. This is useful for tracing between host and guest VMs.</p>
<p><b>-d</b> <i>dir</i></p>
<p>This option specifies a directory to write the data files into.</p>
<p><b>-o</b> <i>filename</i></p>
<p>This option overrides the default <i>trace</i> in the <i>trace.HOST:PORT.dat</i> that is created when a remote host connects.</p>
<p><b>-l</b> <i>filename</i></p>
<p>This option writes the output messages to a log file instead of standard output.</p>
<p><b>--verbose</b>[=<i>level</i>]</p>
<p>Set the log level. Supported log levels are &quot;none&quot;, &quot;critical&quot;, &quot;error&quot;, &quot;warning&quot;, &quot;info&quot;, &quot;debug&quot;, &quot;all&quot; or their identifiers &quot;0&quot;, &quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;, &quot;5&quot;, &quot;6&quot;. Setting the log level to specific value enables all logs from that and all previous levels. The level will default to &quot;info&quot; if one is not specified.</p> <pre>Example: enable all critical, error and warning logs</pre>  <pre>trace-cmd listen --verbose=warning</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
