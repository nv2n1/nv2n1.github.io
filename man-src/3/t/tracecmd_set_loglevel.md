---
title: "tracecmd_set_loglevel(3)"
name: "tracecmd_set_loglevel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_set_loglevel/"
description: "tracecmd_set_loglevel – Set log level of the library"
---

<p>tracecmd_set_loglevel – Set log level of the library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
int tracecmd_set_loglevel(enum tep_loglevel level);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tracecmd_set_loglevel()</b> function sets the level of the library logs that will be printed on the console. See <b>libtraceevent(3)</b> for detailed desciription of the log levels. Setting the log level to specific value means that logs from the previous levels will be printed too. For example <i>TEP_LOG_WARNING</i> will print any logs with severity <i>TEP_LOG_WARNING</i>, <i>TEP_LOG_ERROR</i> and <i>TEP_LOG_CRITICAL</i>. The default log level is <i>TEP_LOG_CRITICAL</i>. When a new level is set, it is also propagated to the libtracefs and libtraceevent.</p> <h2>EXAMPLE</h2> <pre>#include &lt;trace-cmd.h&gt;
...
tracecmd_set_loglevel(TEP_LOG_ALL);
...
/* call libtracecmd, libtracefs or libtraceevent APIs and observe any logs they produce */
...
tracecmd_set_loglevel(TEP_LOG_CRITICAL);</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtracefs(3)</b>, <b>libtraceevent(3)</b>, <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> <b><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</b></p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracecmd is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2021 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>tz.stoyanov@gmail.com</dd>
</dl>
<p>mailto:tz.stoyanov@gmail.com</p>
<dl> 
<dt> 3.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
