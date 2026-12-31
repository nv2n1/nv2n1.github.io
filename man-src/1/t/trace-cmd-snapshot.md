---

title: "trace-cmd-snapshot(1)"
name: "trace-cmd-snapshot"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trace-cmd-snapshot/"
description: "trace-cmd-snapshot – take, reset, free, or show a Ftrace kernel snapshot"
---

<p>trace-cmd-snapshot – take, reset, free, or show a Ftrace kernel snapshot</p> <h2>SYNOPSIS</h2>
<pre><code>trace-cmd snapshot [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1) snapshot controls or displays the Ftrace Linux kernel snapshot feature (if the kernel supports it). This is useful to &quot;freeze&quot; an instance of a live trace but without stopping the trace.</p>
 <pre> trace-cmd start -p function
 trace-cmd snapshot -s
 trace-cmd snapshot
[ dumps the content of buffer at 'trace-cmd snapshot -s' ]
 trace-cmd snapshot -s
 trace-cmd snapshot
[ dumps the new content of the buffer at the last -s operation ]</pre> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>Take a snapshot of the currently running buffer.</p>
<p><b>-r</b></p>
<p>Clear out the buffer.</p>
<p><b>-f</b></p>
<p>Free the snapshot buffer. The buffer takes up memory inside the kernel. It is best to free it when not in use. The first -s operation will allocate it if it is not already allocated.</p>
<p><b>-c</b> <i>cpu</i></p>
<p>Operate on a per cpu snapshot (may not be fully supported by all kernels)</p>
<p><b>-B</b> <i>buf</i></p>
<p>If a buffer instance was created, then the <b>-B</b> option will operate on the snapshot within the buffer.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1), <a href="/docs/linux/man/1-trace-cmd-record/">trace-cmd-record</a>(1), <a href="/docs/linux/man/1-trace-cmd-report/">trace-cmd-report</a>(1), <a href="/docs/linux/man/1-trace-cmd-start/">trace-cmd-start</a>(1), <a href="/docs/linux/man/1-trace-cmd-extract/">trace-cmd-extract</a>(1), <a href="/docs/linux/man/1-trace-cmd-reset/">trace-cmd-reset</a>(1), <a href="/docs/linux/man/1-trace-cmd-split/">trace-cmd-split</a>(1), <a href="/docs/linux/man/1-trace-cmd-list/">trace-cmd-list</a>(1), <a href="/docs/linux/man/1-trace-cmd-listen/">trace-cmd-listen</a>(1)</p> <h2>AUTHOR</h2>
<p>Written by Steven Rostedt, &lt;<b>rostedt@goodmis.org</b>[1]&gt;</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
