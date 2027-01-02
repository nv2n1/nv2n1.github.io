---
title: "tracefs_filter_pid_function_clear(3)"
name: "tracefs_filter_pid_function_clear"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_filter_pid_function_clear/"
description: "tracefs_filter_pid_function, tracefs_filter_pid_events, tracefs_filter_pid_function_clear, tracefs_filter_pid_events_clear – Add and remove PID filtering for functions and events"
---

<p>tracefs_filter_pid_function, tracefs_filter_pid_events, tracefs_filter_pid_function_clear, tracefs_filter_pid_events_clear – Add and remove PID filtering for functions and events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_filter_pid_function(struct tracefs_instance *instance, int pid,
                                bool reset, bool notrace);
int tracefs_filter_pid_function_clear(struct tracefs_instance *instance, bool notrace);
int tracefs_filter_pid_events(struct tracefs_instance *instance, int pid,
                             bool reset, bool notrace);
int tracefs_filter_pid_events_clear(struct tracefs_instance *instance, bool notrace);</code></pre><h2>DESCRIPTION</h2>
<p>Both events and functions can be filtered by PID, but they are done separately. PID filtering for functions affect the function and function_graph tracer, where as PID filtering for events affect all events such as <i>sched_switch</i> and <i>sched_waking</i>. If the <b>TRACEFS_OPTION_FUNCTION_FORK</b> is enabled (see <b>tracefs_option_enable</b>(3)), any PID that is set as part of the function PID filtering will automatically have its children added when they are spawned, as well as the PID removed when they exit. If the <b>TRACEFS_OPTION_EVENT_FORK</b> is set, the same is true for event PID filtering. This also includes the <i>notrace</i> option where the child threads and processes of PIDs that are labled as notrace will also not be traced.</p>
<p>The <b>tracefs_filter_pid_function()</b> affects function PID filtering and <b>tracefs_filter_pid_events()</b> affects the PID event filtering. For both functions, they add a <i>pid</i> to be filtered in the given <i>instance</i>. If <i>reset</i> is true, then any PIDs already being filtered will be removed, otherwise the <i>pid</i> is simply added to the filtering. If <i>notrace</i> is true, then the PID is added to the list of PIDs that are not to be traced. Note, that <i>reset</i> only affects the list associated with <i>notrace</i>. That is, if both <i>reset</i> and <i>notrace</i> are true, then it will not affect PIDs that are to be traced. Same is if <i>reset</i> is true and <i>notrace</i> is false, it will not affect PIDs that are not to be traced.</p>
<p>The <b>tracefs_filter_pid_function_clear()</b> affects function PID filtering and <b>tracefs_filter_pid_events_clear()</b> affects the PID event filtering. For both functions it will clear all the PIDs that are being filtered for the given filter. If <i>notrace</i> is true it clears all the PIDs that are not to be traced otherwise if it is false, it clears all the PIDs that are to be traced.</p> <h2>RETURN VALUE</h2>
<p>All the functions return 0 on success and -1 on error.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;ctype.h&gt;
#include &lt;tracefs.h&gt;
static void usage(char **argv)
{
        fprintf(stderr, &quot;usage: %s [-e|-f][-c|-n] pid [pid ...]\n&quot;, argv[0]);
        fprintf(stderr, &quot;   -e enable event filter\n&quot;);
        fprintf(stderr, &quot;   -f enable function filter\n&quot;);
        fprintf(stderr, &quot;     (default is both, function and event)\n&quot;);
        fprintf(stderr, &quot;   -c clear the filter\n&quot;);
        fprintf(stderr, &quot;   -n notrace filter\n&quot;);
        exit(-1);
}
int main (int argc, char **argv)
{
        bool events = false;
        bool funcs = false;
        bool neg = false;
        bool clear = false;
        bool reset = true;
        int i;
        for (i = 1; i &lt; argc &amp;&amp; argv[i][0] == '-'; i++) {
                char *arg = argv[i];
                int c;
                for (c = 1; arg[c]; c++) {
                        switch (arg[c]) {
                        case 'e': events = true; break;
                        case 'f': funcs = true; break;
                        case 'n': neg = true; break;
                        case 'c': clear = true; break;
                        default:
                                usage(argv);
                        }
                }
                if (c == 1)
                        usage(argv);
        }
        if (i == argc &amp;&amp; !clear)
                usage(argv);
        if (!events &amp;&amp; !funcs) {
                events = true;
                funcs = true;
        }
        if (clear) {
                if (events)
                        tracefs_filter_pid_events_clear(NULL, neg);
                if (funcs)
                        tracefs_filter_pid_function_clear(NULL, neg);
                exit(0);
        }
        for (; i &lt; argc; i++) {
                int pid = atoi(argv[i]);
                if (events)
                        tracefs_filter_pid_events(NULL, pid, reset, neg);
                if (funcs)
                        tracefs_filter_pid_function(NULL, pid, reset, neg);
                reset = false;
        }
        exit(0);
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_hist_alloc</b>(3), <b>tracefs_hist_alloc_2d</b>(3), <b>tracefs_hist_alloc_nd</b>(3), <b>tracefs_hist_free</b>(3), <b>tracefs_hist_add_key</b>(3), <b>tracefs_hist_add_value</b>(3), <b>tracefs_hist_add_name</b>(3), <b>tracefs_hist_start</b>(3), <b>tracefs_hist_destory</b>(3), <b>tracefs_hist_add_sort_key</b>(3), <b>tracefs_hist_sort_key_direction</b>(3)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[2]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2023 Google, LLC. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>rostedt@goodmis.org</dd>
</dl>
<p>mailto:rostedt@goodmis.org</p>
<dl> 
<dt> 2.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
