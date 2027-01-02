---
title: "tep_plugin_print_options(3)"
name: "tep_plugin_print_options"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tep_plugin_print_options/"
description: "tep_print_printk, tep_print_funcs, tep_set_test_filters, tep_plugin_print_options – Print libtraceevent internal information."
---

<p>tep_print_printk, tep_print_funcs, tep_set_test_filters, tep_plugin_print_options – Print libtraceevent internal information.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
void tep_print_printk(struct tep_handle *tep);
void tep_print_funcs(struct tep_handle *tep);
void tep_set_test_filters(struct tep_handle *tep, int test_filters);
void tep_plugin_print_options(struct trace_seq *s);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tep_print_printk()</b> function prints the printk string formats that were stored for this tracing session. The <i>tep</i> argument is trace event parser context.</p>
<p>The <b>tep_print_funcs()</b> function prints the stored function name to address mapping for this tracing session. The <i>tep</i> argument is trace event parser context.</p>
<p>The <b>tep_set_test_filters()</b> function sets a flag to test a filter string. If this flag is set, when <b>tep_filter_add_filter_str()</b> API as called, it will print the filter string instead of adding it. The <i>tep</i> argument is trace event parser context. The <i>test_filters</i> argument is the test flag that will be set.</p>
<p>The <b>tep_plugin_print_options()</b> function writes a list of the registered plugin options into <i>s</i>.</p> <h2>EXAMPLE</h2> <pre>#include &lt;event-parse.h&gt;
#include &lt;trace-seq.h&gt;
...
struct tep_handle *tep = tep_alloc();
...
        tep_print_printk(tep);
...
        tep_print_funcs(tep);
...
struct tep_event_filter *filter = tep_filter_alloc(tep);
        tep_set_test_filters(tep, 1);
        tep_filter_add_filter_str(filter, &quot;sched/sched_wakeup:target_cpu==1&quot;);
        tep_set_test_filters(tep, 0);
        tep_filter_free(filter);
...
struct trace_seq seq;
trace_seq_init(&amp;seq);
        tep_plugin_print_options(&amp;s);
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
