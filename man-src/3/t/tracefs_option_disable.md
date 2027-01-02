---
title: "tracefs_option_disable(3)"
name: "tracefs_option_disable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_option_disable/"
description: "tracefs_option_enable, tracefs_option_disable, tracefs_option_name – Various trace option functions."
---

<p>tracefs_option_enable, tracefs_option_disable, tracefs_option_name – Various trace option functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_option_enable(struct tracefs_instance *instance, enum tracefs_option_id id);
int tracefs_option_disable(struct tracefs_instance *instance, enum tracefs_option_id id);
const char *tracefs_option_name(enum tracefs_option_id id);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to enable and disable ftrace options and to get the name of an option.</p>
<p>The <b>tracefs_option_enable()</b> function enables the option with <i>id</i> in the given <i>instance</i>. If <i>instance</i> is NULL, the option is enabled in the top trace instance.</p>
<p>The <b>tracefs_option_disable()</b> function disables the option with <i>id</i> in the given <i>instance</i>. If <i>instance</i> is NULL, the option is disabled in the top trace instance.</p>
<p>The <b>tracefs_option_name()</b> function returns a string, representing the option with <i>id</i>. The string must <b>not</b> be freed.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_option_enable()</b> and <b>tracefs_option_disable()</b> functions return 0 if the state of the option is set successfully, or -1 in case of an error.</p>
<p>The <b>tracefs_option_name()</b> function returns string with option name, or &quot;unknown&quot; in case of an error. The returned string must <b>not</b> be freed.</p> <h2>EXAMPLE</h2> <pre>#include &lt;tracefs.h&gt;
...
if (tracefs_option_enable(NULL, TRACEFS_OPTION_ANNOTATE)) {
        /* Failed to enable annotate option in top trace instance */
}
...
if (tracefs_option_disable(NULL, TRACEFS_OPTION_CONTEXT_INFO)) {
        /* Failed to disable context info option in top trace instance */
}
...
char *name = tracefs_option_name(TRACEFS_OPTION_FUNC_STACKTRACE);
if (strcmp(name, &quot;unknown&quot;)) {
        /* Cannot get the name of the option */
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2020 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
