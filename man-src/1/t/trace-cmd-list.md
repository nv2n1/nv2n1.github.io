---

title: "trace-cmd-list(1)"
name: "trace-cmd-list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-list/"
description: "trace-cmd-list – list available plugins, events or options for Ftrace."
---

<p>trace-cmd-list – list available plugins, events or options for Ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd list [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) list displays the available plugins, events or Ftrace options that are configured on the current machine. If no option is given, then it lists all plugins, event systems, events and Ftrace options to standard output.</p> <h2>OPTIONS</h2>
<p><b>-e</b> [<i>regex</i>]</p>
<p>This option will list the available events that are enabled on the local system.</p> <pre>It takes an optional argument that uses 'regcomp(3)' expressions to seach.</pre>  <pre>trace-cmd list -e '^sys.*'</pre> <p><b>-F</b></p>
<p>Used with <b>-e</b> <i>regex</i> to show the fields of the event.</p>
<p><b>--full</b></p>
<p>Used with <b>-F</b> which will show the &quot;print fmt&quot; of the event along with the fields.</p>
<p><b>-l</b></p>
<p>Used with <b>-e</b> <i>regex</i> to show those events filters.</p>
<p><b>-R</b></p>
<p>Used with <b>-e</b> <i>regex</i> to show those events triggers.</p>
<p><b>-s</b></p>
<p>This option will list the available event systems.</p>
<p><b>-t</b></p>
<p>This option will list the available tracers that are enabled on the local system.</p>
<p><b>-p</b></p>
<p>Same as <b>-t</b> and only for legacy purposes.</p>
<p><b>-o</b></p>
<p>This option will list the available Ftrace options that are configured on the local system.</p>
<p><b>-f</b> [<i>regex</i>]</p>
<p>This option will list the available filter functions. These are the list of functions on the system that you can trace, or filter on. It takes an optional argument that uses <i><a href="/docs/linux/man/3-regcomp/">regcomp</a>(3)</i> expressions to seach.</p> <pre>trace-cmd list -f '^sched.*'</pre>  <pre>If *--proto* is also added to the command line, the functions will also have
show their prototypes if BTF is available.</pre> <p><b>--proto</b></p>
<p>If BTF is available on the running kernel, it will also show the function parameters with <b>-f</b>.</p>
<p><b>-P</b></p>
<p>List the plugin files that get loaded on trace-cmd report.</p>
<p><b>-O</b></p>
<p>List plugin options that can be used by trace-cmd report <b>-O</b> option.</p>
<p><b>-B</b></p>
<p>List defined buffer instances (sub buffers).</p>
<p><b>-C</b></p>
<p>List defined clocks that can be used with trace-cmd record -C. The one in brackets ([]) is the active clock.</p>
<p><b>-c</b></p>
<p>List the available trace file compression algorithms.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
