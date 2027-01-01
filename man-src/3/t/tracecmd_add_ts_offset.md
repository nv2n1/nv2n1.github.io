---
title: "tracecmd_add_ts_offset(3)"
name: "tracecmd_add_ts_offset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_add_ts_offset/"
description: "tracecmd_get_first_ts, tracecmd_add_ts_offset, tracecmd_get_tsc2nsec – Handle time stamps from a trace file."
---

<p>tracecmd_get_first_ts, tracecmd_add_ts_offset, tracecmd_get_tsc2nsec – Handle time stamps from a trace file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
unsigned long long tracecmd_get_first_ts(struct tracecmd_input *handle);
void tracecmd_add_ts_offset(struct tracecmd_input *handle, long long offset);
int tracecmd_get_tsc2nsec(struct tracecmd_input *handle, int *mult, int pass[*]shift, unsigned long long *offset);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to read tracing data from a trace file opened with <i>tracecmd_open()(3)</i>, <i>tracecmd_open_fd()(3)</i> or <i>tracecmd_open_head()(3)</i>.</p>
<p>The <b>tracecmd_get_first_ts()</b> function returns the time stamp of the first record in the <i>handle</i>.</p>
<p>The <b>tracecmd_add_ts_offset()</b> function adds an offset to each of the records in the <i>handle</i> that represents a trace file. This is useful for associating two different tracing files by their offset (for example a trace file from a host and a trace file from a guest that were not synchronized when created).</p>
<p>The <b>tracecmd_get_tsc2nsec</b> returns the calculation values that convert the raw timestamp into nanoseconds. The parameters are pointers to the storage to save the values, or NULL to ignore them. The multiplier will be saved in <i>mult</i>, the shift value will be saved in <i>shift</i>, and the offset value will be saved in <i>offset</i>, if the corresponding parameters are not NULL.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracecmd_get_first_ts()</b> function returns the timestamp of the first record in a trace file for the given <i>handle</i>.</p>
<p>The <b>tracecmd_get_tsc2nsec</b>() returns 0 if the tracing clock supports the shift values and -1 otherwise. Note, that if the trace file has the TSC2NSEC option, the values returned in the parameters may still be valid even if the function itself returns -1. The return value only notes if the values will be used in the calculations of the given clock.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;trace-cmd.h&gt;
static int print_events(struct tracecmd_input *handle, struct tep_record *record, int cpu, void *data)
{
        static struct trace_seq seq;
        struct tep_handle *tep = tracecmd_get_tep(handle);
        const char *file = tracecmd_get_private(handle);
        if (!seq.buffer)
                trace_seq_init(&amp;seq);
        trace_seq_reset(&amp;seq);
        trace_seq_printf(&amp;seq, &quot;%s: &quot;, file);
        tep_print_event(tep, &amp;seq, record, &quot;%6.1000d [%03d] %s-%d %s: %s\n&quot;,
                        TEP_PRINT_TIME, TEP_PRINT_CPU, TEP_PRINT_COMM, TEP_PRINT_PID,
                        TEP_PRINT_NAME, TEP_PRINT_INFO);
        trace_seq_terminate(&amp;seq);
        trace_seq_do_printf(&amp;seq);
        return 0;
}
int main(int argc, char **argv)
{
        struct tracecmd_input **handles = NULL;
        unsigned long long ts, first_ts = 0;
        unsigned long long offset;
        int multi;
        int shift;
        int nr_handles = 0;
        int ret;
        int i;
        if (argc &lt; 2) {
                printf(&quot;usage: %s trace.dat [trace.dat ...]\n&quot;, argv[0]);
                exit(-1);
        }
        for (i = 1; i &lt; argc; i++) {
                handles = realloc(handles, sizeof(*handles) * (nr_handles + 1));
                if (!handles)
                        exit(-1);
                handles[nr_handles] = tracecmd_open(argv[i], 0);
                if (!handles[nr_handles])
                        exit(-1);
                ret = tracecmd_get_tsc2nsec(handles[nr_handles], &amp;multi, &amp;shift, &amp;offset);
                if (!ret)
                        printf(&quot; %s has tsc2nsec calculations of mult:%d shift:%d offset:%lld\n&quot;,
                                argv[i], multi, shift, offset);
                tracecmd_set_private(handles[nr_handles], argv[i]);
                ts = tracecmd_get_first_ts(handles[nr_handles]);
                if (!first_ts || ts &lt; first_ts)
                        first_ts = ts;
                nr_handles++;
        }
        /* Set the time stamp to start at the first record found */
        for (i = 0; i &lt; nr_handles; i++)
                tracecmd_add_ts_offset(handles[i], -first_ts);
        tracecmd_iterate_events_multi(handles, nr_handles, print_events, NULL);
        for (i = 0; i &lt; nr_handles; i++)
                tracecmd_close(handles[i]);
        free(handles);
}</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><i>libtracefs(3)</i>, <i>libtraceevent(3)</i>, <i><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</i> <i><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</i></p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[3]&gt;</p> <h2>LICENSE</h2>
<p>libtracecmd is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/utils/trace-cmd/trace-cmd.git/</b></p> <h2>COPYING</h2>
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
