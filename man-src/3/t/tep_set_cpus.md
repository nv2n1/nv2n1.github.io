---
title: "tep_set_cpus(3)"
name: "tep_set_cpus"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_set_cpus/"
description: "tep_get_cpus, tep_set_cpus – Get / set the number of CPUs, which have a tracing buffer representing it. Note, the buffer may be empty."
---

<p>tep_get_cpus, tep_set_cpus – Get / set the number of CPUs, which have a tracing buffer representing it. Note, the buffer may be empty.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
int tep_get_cpus(struct tep_handle *tep);
void tep_set_cpus(struct tep_handle *tep, int cpus);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_get_cpus()</b> function gets the number of CPUs, which have a tracing buffer representing it. The <i>tep</i> argument is trace event parser context.</p>
<p>The <b>tep_set_cpus()</b> function sets the number of CPUs, which have a tracing buffer representing it. The <i>tep</i> argument is trace event parser context. The <i>cpu</i> argument is the number of CPUs with tracing data.</p> <h2>RETURN VALUE</h2>
<p>The <b>tep_get_cpus()</b> functions returns the number of CPUs, which have tracing data recorded.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
        tep_set_cpus(tep, 5);
...
        printf(&quot;We have tracing data for %d CPUs&quot;, tep_get_cpus(tep));</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
