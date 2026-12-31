---

title: "trace-cmd-reset(1)"
name: "trace-cmd-reset"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-reset/"
description: "trace-cmd-reset – turn off all Ftrace tracing to bring back full performance"
---

<p>trace-cmd-reset – turn off all Ftrace tracing to bring back full performance</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd reset [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) reset command turns off all tracing of Ftrace. This will bring back the performance of the system before tracing was enabled. This is necessary since <i><a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1)</i>, <i><a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1)</i> and <i><a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1)</i> do not disable the tracer, event after the data has been pulled from the buffers. The rational is that the user may want to manually enable the tracer with the Ftrace pseudo file system, or examine other parts of Ftrace to see what trace-cmd did. After the reset command happens, the data in the ring buffer, and the options that were used are all lost.</p> <h2>OPTIONS</h2>
<p>Please note that the order that options are specified on the command line is significant. See EXAMPLES.</p>
<p><b>-b</b> <i>buffer_size</i></p>
<p>When the kernel boots, the Ftrace ring buffer is of a minimal size (3 pages per CPU). The first time the tracer is used, the ring buffer size expands to what it was set for (default 1.4 Megs per CPU).</p> <pre>If no more tracing is to be done, this option allows you to shrink the
ring buffer down to free up available memory.</pre>  <pre>trace-cmd reset -b 1</pre>  <pre>The buffer instance affected is the one (or ones) specified by the most
recently preceding *-B*, *-t*, or *-a* option:</pre>  <pre>When used after *-B*, resizes the buffer instance that precedes it on
the command line.</pre>  <pre>When used after *-a*, resizes all buffer instances except the top one.</pre>  <pre>When used after *-t* or before any *-B* or *-a*, resizes the top
instance.</pre> <p><b>-B</b> <i>buffer-name</i></p>
<p>If the kernel supports multiple buffers, this will reset the trace for only the given buffer. It does not affect any other buffer. This may be used multiple times to specify different buffers. The top level buffer will not be reset if this option is given (unless the <b>-t</b> option is also supplied).</p>
<p><b>-a</b></p>
<p>Reset the trace for all existing buffer instances. When this option is used, the top level instance will not be reset unless <b>-t</b> is given.</p>
<p><b>-d</b></p>
<p>This option deletes the instance buffer(s) specified by the most recently preceding <b>-B</b> or <b>-a</b> option. Because the top-level instance buffer cannot be deleted, it is invalid to use this immediately following <b>-t</b> or prior to any <b>-B</b> or <b>-a</b> option on the command line.</p>
<p><b>-t</b></p>
<p>Resets the top level instance buffer. Without the <b>-B</b> or <b>-a</b> option this is the same as the default. But if <b>-B</b> or <b>-a</b> is used, this is required if the top level instance buffer should also be reset.</p>
<p><b>-k</b> <i>dynevent-name</i></p>
<p>This option allows preserving specified dynamic event during reset. Valid parameters are <b>kprobe</b>, <b>kretprobe</b>, <b>uprobe</b>, <b>uretprobe</b>, <b>eprobe</b>, <b>synth</b> and <b>all</b> (for keeping all dynamic events). This may be used multiple times to specify different dynamic event types.</p> <h2>EXAMPLES</h2>
<p>Reset tracing for instance-one and set its per-cpu buffer size to 4096kb. Also deletes instance-two. The top level instance and any other instances remain unaffected:</p>
 <pre>trace-cmd reset -B instance-one -b 4096 -B instance-two -d</pre> <p>Delete all instance buffers. Top level instance remains unaffected:</p>
 <pre>trace-cmd reset -a -d</pre> <p>Delete all instance buffers and also reset the top instance:</p>
 <pre>trace-cmd reset -t -a -d</pre> <p>Invalid. This command implies an attempt to delete the top instance:</p>
 <pre>trace-cmd reset -a -t -d</pre> <p>Reset the top instance and set its per-cpu buffer size to 1024kb. If any instance buffers exist, they will be unaffected:</p>
 <pre>trace-cmd reset -b 1024</pre> <p>Prevent <b>kprobes</b> and <b>kretprobes</b> from being destroyed during reset:</p>
 <pre>trace-cmd reset -k kprobe -k kretprobe</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-stop/">trace-cmd-stop</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
