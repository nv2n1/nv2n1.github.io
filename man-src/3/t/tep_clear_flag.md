---
title: "tep_clear_flag(3)"
name: "tep_clear_flag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_clear_flag/"
description: "tep_set_flag, tep_clear_flag, tep_test_flag – Manage flags of trace event parser context."
---

<p>tep_set_flag, tep_clear_flag, tep_test_flag – Manage flags of trace event parser context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
enum tep_flag {
        TEP_NSEC_OUTPUT,
        TEP_DISABLE_SYS_PLUGINS,
        TEP_DISABLE_PLUGINS
};
void tep_set_flag(struct tep_handle *tep, enum tep_flag flag);
void tep_clear_flag(struct tep_handle *tep, enum tep_flag flag);
bool tep_test_flag(struct tep_handle *tep, enum tep_flag flag);</code></pre><h2>DESCRIPTION</h2>
<p>Trace event parser context flags are defined in <b>enum tep_flag</b>:</p>
 <pre><i>TEP_NSEC_OUTPUT</i> - print event’s timestamp in nano seconds, instead of micro seconds.
<i>TEP_DISABLE_SYS_PLUGINS</i> - disable plugins, located in system’s plugin
                        directory. This directory is defined at library compile
                        time, and usually depends on library installation
                        prefix: (install_preffix)/lib/traceevent/plugins
<i>TEP_DISABLE_PLUGINS</i> - disable all library plugins:
                        - in system’s plugin directory
                        - in directory, defined by the environment variable <i>TRACEEVENT_PLUGIN_DIR</i>
                        - in user’s home directory, <i>~/.traceevent/plugins</i></pre> <p>Note: plugin related flags must me set before calling <b>tep_load_plugins()</b> API.</p>
<p>The <b>tep_set_flag()</b> function sets <i>flag</i> to <i>tep</i> context.</p>
<p>The <b>tep_clear_flag()</b> function clears <i>flag</i> from <i>tep</i> context.</p>
<p>The <b>tep_test_flag()</b> function tests if <i>flag</i> is set to <i>tep</i> context.</p> <h2>RETURN VALUE</h2>
<p><b>tep_test_flag()</b> function returns true if <i>flag</i> is set, false otherwise.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
/* Print timestamps in nanoseconds */
tep_set_flag(tep,  TEP_NSEC_OUTPUT);
...
if (tep_test_flag(tep, TEP_NSEC_OUTPUT)) {
        /* print timestamps in nanoseconds */
} else {
        /* print timestamps in microseconds */
}
...
/* Print timestamps in microseconds */
tep_clear_flag(tep, TEP_NSEC_OUTPUT);
...</pre> <h2>FILES</h2> <pre><b>event-parse.h</b>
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
