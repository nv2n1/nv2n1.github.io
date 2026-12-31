---

title: "trace-cmd(1)"
name: "trace-cmd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd/"
description: "trace-cmd – interacts with Ftrace Linux kernel internal tracer"
---

<p>trace-cmd – interacts with Ftrace Linux kernel internal tracer</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd COMMAND [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) command interacts with the Ftrace tracer that is built inside the Linux kernel. It interfaces with the Ftrace specific files found in the debugfs file system under the tracing directory. A <i>COMMAND</i> must be specified to tell trace-cmd what to do.</p> <h2>COMMANDS</h2> <pre>record  - record a live trace and write a trace.dat file to the
          local disk or to the network.</pre>  <pre>set     - set a ftrace configuration parameter.</pre>  <pre>report  - reads a trace.dat file and converts the binary data to a
          ASCII text readable format.</pre>  <pre>stream  - Start tracing and read the output directly</pre>  <pre>profile - Start profiling and read the output directly</pre>  <pre>hist    - show a histogram of the events.</pre>  <pre>stat    - show tracing (ftrace) status of the running system</pre>  <pre>options - list the plugin options that are available to *report*</pre>  <pre>start   - start the tracing without recording to a trace.dat file.</pre>  <pre>stop    - stop tracing (only disables recording, overhead of tracer
          is still in effect)</pre>  <pre>restart - restart tracing from a previous stop (only effects recording)</pre>  <pre>extract - extract the data from the kernel buffer and create a trace.dat
          file.</pre>  <pre>show    - display the contents of one of the Ftrace Linux kernel tracing files</pre>  <pre>reset   - disables all tracing and gives back the system performance.
          (clears all data from the kernel buffers)</pre>  <pre>clear   - clear the content of the Ftrace ring buffers.</pre>  <pre>split   - splits a trace.dat file into smaller files.</pre>  <pre>list    - list the available plugins or events that can be recorded.</pre>  <pre>listen  - open up a port to listen for remote tracing connections.</pre>  <pre>agent   - listen on a vsocket for trace clients</pre>  <pre>setup-guest - create FIFOs for tracing guest VMs</pre>  <pre>restore - restore the data files of a crashed run of trace-cmd record</pre>  <pre>snapshot- take snapshot of running trace</pre>  <pre>stack   - run and display the stack tracer</pre>  <pre>check-events - parse format strings for all trace events and return
               whether all formats are parseable</pre>  <pre>convert   - convert trace files</pre>  <pre>attach   - attach a host trace.dat file to a guest trace.dat file</pre>  <pre>dump    - read out the meta data from a trace file</pre> <h2>OPTIONS</h2>
<p><b>-h</b>, --help</p>
<p>Display the help text.</p>
<p>Other options see the man page for the corresponding command.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-hist/">trace-cmd-hist</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-restore/">trace-cmd-restore</a>(1), <a href="/docs/linux/man/1-trace-cmd-stack/">trace-cmd-stack</a>(1), trace-cmd-convert(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1), <a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5), <a href="/docs/linux/man/1-trace-cmd-check-events/">trace-cmd-check-events</a>(1), <a href="/docs/linux/man/1-trace-cmd-stat/">trace-cmd-stat</a>(1), trace-cmd-attach(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
