---
title: "tep_set_loglevel(3)"
name: "tep_set_loglevel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_set_loglevel/"
description: "tep_set_loglevel – Set log level of the library"
---

<p>tep_set_loglevel – Set log level of the library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_loglevel {
        TEP_LOG_NONE = 0,
        TEP_LOG_CRITICAL,
        TEP_LOG_ERROR,
        TEP_LOG_WARNING,
        TEP_LOG_INFO,
        TEP_LOG_DEBUG,
        TEP_LOG_ALL
};
int tep_set_loglevel(enum tep_loglevel level);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_set_loglevel()</b> function sets the level of the library logs that will be printed on the console. Library log levels are:</p>
 <pre>        <i>TEP_LOG_NONE</i> - Do not print any logs.
        <i>TEP_LOG_CRITICAL</i> - Print critical logs, problem that may cause a crash.
        <i>TEP_LOG_ERROR</i> - Print error logs, problem that could break the main logic of an API.
        <i>TEP_LOG_WARNING</i> - Print warnings, problem that could limit the result of an API.
        <i>TEP_LOG_INFO</i> - Print information about normal execution of an API.
        <i>TEP_LOG_DEBUG</i> - Print debug information.
        <i>TEP_LOG_ALL</i> - Print logs from all levels.</pre> <p>Setting the log level to specific value means that logs from the previous levels will be printed too. For example <i>TEP_LOG_WARNING</i> will print any logs with severity <i>TEP_LOG_WARNING</i>, <i>TEP_LOG_ERROR</i> and <i>TEP_LOG_CRITICAL</i>. The default log level is <i>TEP_LOG_CRITICAL</i>.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
tep_set_loglevel(TEP_LOG_ALL);
...
/* call libtraceevent APIs and observe any logs they produce */
...
tep_set_loglevel(TEP_LOG_CRITICAL);</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltraceevent</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;, author of <b>libtraceevent</b>.
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;, author of this man page.</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtraceevent is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtraceevent.git/</b></p> <h2>NOTES</h2>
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
