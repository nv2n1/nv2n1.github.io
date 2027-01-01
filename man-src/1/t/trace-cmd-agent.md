---
title: "trace-cmd-agent(1)"
name: "trace-cmd-agent"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-agent/"
description: "trace-cmd-agent – Run as an agent on a machine (to be controlled by another machine)"
---

<p>trace-cmd-agent – Run as an agent on a machine (to be controlled by another machine)</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd agent [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) agent listens over a vsocket (for virtual machines) or a TCP port for connections to control the tracing of the machine. The agent will then start tracing on the local machine and pass the data to the controlling connection.</p> <h2>OPTIONS</h2>
<p><b>-N</b> <i>client</i></p>
<p>Listen over TCP instead of a vsocket. Must pass in a client host name or IP address to allow connection to. It will only connect to the specified client. Note, any process on that client can control the agent.</p> <pre>*This is a very insecure setting. Only use on a trusted network*
*Only use if the client machine is totally trusted*</pre> <p><b>-p</b> <i>port</i></p>
<p>This option will specify the port to listen to.</p>
<p><b>-D</b></p>
<p>This options causes trace-cmd agent to go into a daemon mode and run in the background.</p>
<p><b>-P</b> <i>cid</i></p>
<p>Allow an agent to also act as a proxy server, where it can be run on a host and connect with a guest. <i>cid</i> is the context ID (see <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7)) of the client (e.g., guest VM) it will allow to connect.</p>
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
