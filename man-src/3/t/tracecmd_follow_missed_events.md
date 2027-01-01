---
title: "tracecmd_follow_missed_events(3)"
name: "tracecmd_follow_missed_events"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracecmd_follow_missed_events/"
description: "tracecmd_iterate_events, tracecmd_iterate_events_multi, tracecmd_follow_event, tracecmd_follow_missed_events, tracecmd_filter_add, tracecmd_iterate_reset – Read events from a trace file"
---

<p>tracecmd_iterate_events, tracecmd_iterate_events_multi, tracecmd_follow_event, tracecmd_follow_missed_events, tracecmd_filter_add, tracecmd_iterate_reset – Read events from a trace file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace-cmd.h&gt;
int tracecmd_iterate_events(struct tracecmd_input *handle,
                            cpu_set_t *cpus, int cpu_size,
                            int (*callback)(struct tracecmd_input *,
                                            struct tep_record *,
                                            int, void *),
                            void *callback_data);
int tracecmd_iterate_events_multi(struct tracecmd_input **handles,
                                  int nr_handles,
                                  int (*callback)(struct tracecmd_input *,
                                                           struct tep_record *,
                                                           int, void *),
                                  void *callback_data);
int tracecmd_iterate_events_reverse(struct tracecmd_input *handle,
                            cpu_set_t *cpus, int cpu_size,
                            int (*callback)(struct tracecmd_input *,
                                            struct tep_record *,
                                            int, void *),
                            void *callback_data, bool cont);
int tracecmd_follow_event(struct tracecmd_input *handle,
                          const char *system, const char *event_name,
                          int (*callback)(struct tracecmd_input *,
                                          struct tep_event *,
                                          struct tep_record *,
                                          int, void *),
                          void *callback_data);
int tracecmd_follow_missed_events(struct tracecmd_input *handle,
                                   int (*callback)(struct tracecmd_input *,
                                                   struct tep_event *,
                                                   struct tep_record *,
                                                   int, void *),
                                   void *callback_data);
struct tracecmd_filter *tracecmd_filter_add(struct tracecmd_input handle,
                                            const char *filter_str, bool neg);
int *tracecmd_iterate_reset(struct tracecmd_input *handle);</code></pre><h2>DESCRIPTION</h2>
<p>This set of APIs can be used to iterate over events after opening a trace file using one of the open functions like <b>tracecmd_open(3)</b> or <b>tracecmd_open_fd(3)</b>.</p>
<p>The function <b>tracecmd_iterate_events()</b> will iterate through all the events in the trace file defined by <i>handle</i>, where <i>handle</i> is returned from one of the <b>tracecmd_open(3)</b> functions. It will call the <i>callback</i>() function on the events on the CPUs defined by <i>cpus</i>. The <i>cpu_size</i> must be the size of <i>cpus</i> (see <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a>(3)</b>). If <i>cpus</i> is NULL, then <i>cpu_size</i> is ignored and <i>callback()</i> will be called for all events on all CPUs in the trace file. The <i>callback_data</i> is passed to the <i>callback()</i> as its last parameter. <i>callback</i> may be NULL, which is useful if <b>tracecmd_follow_event()</b> is used, but note if <i>callback</i> is NULL, then <i>callback_data</i> is ignored and not sent to the <i>callback</i> of <b>tracecmd_follow_event()</b>.</p>
<p>The function <b>tracecmd_iterate_events_multi()</b> is similar to <b>tracecmd_iterate_events()</b> except that it allows to iterate over more than one trace file. If <b>tracecmd agent(1)</b> is used to get a trace file for both the host and guest, make sure that the host trace file is the first entry in <i>handles</i> and <b>tracecmd_iterate_events_multi()</b> will do the synchronization of the meta data for the guest files that come later in <i>handles</i>. <i>handles</i> is an array of trace file descriptors that were opened by <b>tracecmd_open(3)</b> and friends. Note, unlike <b>tracecmd_iterate_events()</b>, <b>tracecmd_iterate_events_multi()</b> does not filter on CPUs, as it will cause the API to become too complex in knowing which handle to filter the CPUs on. If CPU filtering is desired, then the <i>callback</i> should check the <i>record</i>→cpu to and return 0 if it is not the desired CPU to process. <i>nr_handles</i> denotes the number of elements in <i>handles</i>. The <i>callback_data</i> is passed to the <i>callback</i> as its last parameter. <i>callback</i> may be NULL, which is useful if <b>tracecmd_follow_event()</b> is used, but note if <i>callback</i> is NULL, then <i>callback_data</i> is ignored and not sent to the <i>callback</i> of <b>tracecmd_follow_event()</b>.</p>
<p>The function <b>tracecmd_iterate_events_reverse()</b> works pretty much the same way as <b>tracecmd_iterate_events()</b> works, but instead of calling the <i>callback</i>() function for each event in order of the timestamp, it will call the <i>callback</i>() function for each event in reverse order of the timestamp. If <i>cont</i> is false, it will start by calling the event with the oldest timestamp in the trace.dat file. If <i>cont</i> is set to true, then it will start whereever the current position of the tracing data is. For instance, if the <i>callback()</i> return something other than zero it will exit the iteration. If <b>tracecmd_iterate_events_reverse()</b> is called again with <i>cont</i> to true it will continue where it left off. If <i>cont</i> is false, it will start again at the event with the oldest timestamp. The <i>handle</i>, <i>cpus</i>, <i>cpu_size</i>, and <i>callback_data</i> act the same as <b>tracecmd_iterate_events()</b>.</p>
<p>The <i>callback()</i> for both <b>tracecmd_iterate_events()</b>, <b>tracecmd_iterate_events_reverse()</b> and <b>tracecmd_iterate_events_multi()</b> is of the prototype:</p>
<p>int <i>callback()</i>(struct tracecmd_input *<i>handle</i>, struct tep_record *<i>record</i>, int <i>cpu</i>, void *<i>data</i>);</p>
<p>The <i>handle</i> is the same <i>handle</i> passed to <b>tracecmd_iterate_events()</b> or the current handle of <i>handles</i> passed to <b>tracecmd_iterate_events_multi()</b> that the <i>record</i> belongs to. The <i>record</i> is the current event record. The <i>cpu</i> is the current CPU being processed. Note, for <b>tracecmd_iterate_events_multi()</b> it may not be the actual CPU of the file, but the nth CPU of all the <i>handles</i> put together. Use <i>record</i>→cpu to get the actual CPU that the event is on.</p>
<p>The <b>tracecmd_follow_event()</b> function will attach to a trace file descriptor <i>handle</i> and call the <i>callback</i> when the event described by <i>system</i> and <i>name</i> matches an event in the iteration of <b>tracecmd_iterate_events()</b> or <b>tracecmd_iterate_events_multi()</b>. Note, the <i>cpu</i> is the nth CPU for both <b>tracecmd_iterate_events()</b> and <b>tracecmd_iterate_events_multi()</b>. If the actual CPU of the <i>record</i> is needed, use <i>record</i>→cpu. For <b>tracecmd_iterate_events_multi()</b>, the <i>callback</i> is only called if the <i>handle</i> matches the current trace file descriptor within <i>handles</i>. The <i>callback_data</i> is passed as the last parameter to the <i>callback()</i> function. Note, this <i>callback()</i> function will be called before the <i>callback()</i> function of either <b>tracecmd_iterate_events()</b> or <b>tracecmd_iterate_events_multi()</b>.</p>
<p>The <i>callback()</i> prototype for *tracecmd_follow_event()_ is:</p>
<p>int <i>callback()</i>(struct tracecmd_input *<i>handle</i>, struct tep_event *<i>event, struct tep_record *_record</i>, int <i>cpu</i>, void *<i>data</i>);</p>
<p>The <b>tracecmd_follow_missed_events()</b> function will attach to a trace file descriptor <i>handle</i> and call the <i>callback</i> when missed events are detected. The <i>event</i> will hold the type of event that the <i>record</i> is. The <i>record</i> will hold the information of the missed events. The <i>cpu</i> is the nth CPU for both <b>tracecmd_iterate_events()</b> and <b>tracecmd_iterate_events_multi()</b>. If the CPU that the missed events are for is needed, use <i>record</i>→cpu. If <i>record</i>→missed_events is a positive number, then it holds the number of missed events since the last event on its CPU, otherwise it will be negative, and that will mean that the number of missed events is unknown but missed events exist since the last event on the CPU. The <i>callback</i> and <i>callback_data</i> is the same format as <b>tracecmd_follow_event()</b> above. The missed events <i>callback</i> is called before any of the other <i>callbacks</i> and any filters that were added by <b>tracecmd_filter_add()</b> are ignored. If <i>callback</i> returns a non zero, it will stop the iterator before it calls any of the other iterator callbacks for the given record.</p>
<p>The <b>tracecmd_filter_add()</b> function, adds a filter to <i>handle</i> that affects both <b>tracecmd_iterate_events()</b> and <b>tracecmd_iterate_events_multi()</b>. The <i>filter_str</i> is a character string defining a filter in a format that is defined by <b>tep_filter_add_filter_str(3)</b>. If <i>neg</i> is true, then the events that match the filter will be skipped, otherwise the events that match will execute the <i>callback()</i> function in the iterators.</p>
<p>The <b>tracecmd_iterate_reset()</b> sets the <i>handle</i> back to start at the beginning, so that the next call to <b>tracecmd_iterate_events()</b> starts back at the first event again, instead of continuing where it left off.</p> <h2>RETURN VALUE</h2>
<p>Both <b>tracecmd_iterate_events()</b>, <b>tracecmd_iterate_events_reverse()</b> and <b>tracecmd_iterate_events_multi()</b> return zero if they successfully iterated all events (handling the follow and filters appropriately). Or an error value, which can include returning a non-zero result from the <i>callback()</i> function.</p>
<p><b>tracecmd_iterate_reset()</b> returns 0 on success and -1 if an error occurred. Note, if -1 is returned, a partial reset may have also happened.</p> <h2>EXAMPLE</h2> <pre>#define _GNU_SOURCE
#include &lt;sched.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;getopt.h&gt;
#include &lt;trace-cmd.h&gt;
struct private_data {
        int             cpu;
        const char      *file;
};
static int print_events(struct tracecmd_input *handle, struct tep_record *record, int cpu, void *data)
{
        static struct trace_seq seq;
        struct tep_handle *tep = tracecmd_get_tep(handle);
        struct private_data *pdata = tracecmd_get_private(handle);
        /* For multi handles we need this */
        if (pdata-&gt;cpu &gt;= 0 &amp;&amp; pdata-&gt;cpu != record-&gt;cpu)
                return 0;
        if (!seq.buffer)
                trace_seq_init(&amp;seq);
        trace_seq_reset(&amp;seq);
        trace_seq_printf(&amp;seq, &quot;%s: &quot;, pdata-&gt;file);
        tep_print_event(tep, &amp;seq, record, &quot;%6.1000d [%03d] %s-%d %s: %s\n&quot;,
                        TEP_PRINT_TIME, TEP_PRINT_CPU, TEP_PRINT_COMM, TEP_PRINT_PID,
                        TEP_PRINT_NAME, TEP_PRINT_INFO);
        trace_seq_terminate(&amp;seq);
        trace_seq_do_printf(&amp;seq);
        return 0;
}
static int print_event(struct tracecmd_input *handle, struct tep_event *event,
                       struct tep_record *record, int cpu, void *data)
{
        return print_events(handle, record, cpu, data);
}
static int missed_events(struct tracecmd_input *handle, struct tep_event *event,
                         struct tep_record *record, int cpu, void *data)
{
        if (record-&gt;missed_events &gt; 0)
                printf(&quot;CPU [%03d] has %d missed events\n&quot;,
                         record-&gt;cpu, record-&gt;missed_events);
        else
                printf(&quot;CPU [%03d] has missed events\n&quot;, record-&gt;cpu);
        return 0;
}
static void usage(const char *argv0)
{
        printf(&quot;usage: [-c cpu][-f filter][-e event] %s trace.dat [trace.dat ...]\n&quot;,
               argv0);
        exit(-1);
}
int main(int argc, char **argv)
{
        struct tracecmd_input **handles = NULL;
        const char *filter_str = NULL;
        const char *argv0 = argv[0];
        struct private_data *priv;
        cpu_set_t *cpuset = NULL;
        char *event = NULL;
        size_t cpusize = 0;
        int nr_handles = 0;
        int cpu = -1;
        int i;
        int c;
        while ((c = getopt(argc, argv, &quot;c:f:e:&quot;)) &gt;= 0) {
                switch (c) {
                case 'c':
                        /* filter all trace data to this one CPU. */
                        cpu = atoi(optarg);
                        break;
                case 'f':
                        filter_str = optarg;
                        break;
                case 'e':
                        event = optarg;
                        break;
                default:
                        usage(argv0);
                }
        }
        argc -= optind;
        argv += optind;
        if (argc == 0)
                usage(argv0);
        for (i = 0; i &lt; argc; i++) {
                handles = realloc(handles, sizeof(*handles) * (nr_handles + 1));
                if (!handles)
                        exit(-1);
                handles[nr_handles] = tracecmd_open(argv[i], 0);
                if (!handles[nr_handles]) {
                        perror(argv[i]);
                        exit(-1);
                }
                if (filter_str) {
                        if (tracecmd_filter_add(handles[nr_handles], filter_str, false) == NULL) {
                                perror(&quot;adding filter&quot;);
                                exit(-1);
                        }
                }
                priv = calloc(1, sizeof(*priv));
                if (!priv)
                        exit(-1);
                priv-&gt;file = argv[i];
                priv-&gt;cpu = cpu;
                tracecmd_set_private(handles[nr_handles], priv);
                if (event) {
                        if (tracecmd_follow_event(handles[nr_handles], NULL, event, print_event, NULL) &lt; 0) {
                                printf(&quot;Could not follow event %s for file %s\n&quot;, event, argv[i]);
                                exit(-1);
                        }
                }
                tracecmd_follow_missed_events(handles[nr_handles], missed_events, NULL);
                nr_handles++;
        }
        /* Shortcut */
        if (nr_handles == 1) {
                if (cpu &gt;= 0) {
                        cpuset = CPU_ALLOC(cpu + 1);
                        if (!cpuset)
                                exit(-1);
                        cpusize = CPU_ALLOC_SIZE(cpu + 1);
                        CPU_SET_S(cpu, cpusize, cpuset);
                }
                if (event)
                        tracecmd_iterate_events(handles[0], cpuset, cpusize, NULL, NULL);
                else
                        tracecmd_iterate_events(handles[0], cpuset, cpusize, print_events, NULL);
        } else {
                if (event)
                        tracecmd_iterate_events_multi(handles, nr_handles, NULL, NULL);
                else
                        tracecmd_iterate_events_multi(handles, nr_handles, print_events, NULL);
        }
        for (i = 0; i &lt; nr_handles; i++) {
                priv = tracecmd_get_private(handles[i]);
                free(priv);
                tracecmd_close(handles[i]);
        }
        free(handles);
}</pre> <h2>FILES</h2> <pre><b>trace-cmd.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracecmd</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b>libtracefs(3)</b>, <b>libtraceevent(3)</b>, <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a>(1)</b> <b><a href="/docs/linux/man/5-trace-cmd-dat/">trace-cmd.dat</a>(5)</b></p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
