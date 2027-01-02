---
title: "tracefs_follow_missed_events_clear(3)"
name: "tracefs_follow_missed_events_clear"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_follow_missed_events_clear/"
description: "tracefs_follow_missed_events_clear – Iterate over events in the ring buffer"
---

<p>tracefs_iterate_raw_events, tracefs_iterate_stop, tracefs_follow_event, tracefs_follow_missed_events, tracefs_follow_event_clear, tracefs_follow_missed_events_clear, tracefs_iterate_snapshot_events – Iterate over events in the ring buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_iterate_raw_events(struct tep_handle *tep, struct tracefs_instance *instance,
                                 cpu_set_t *cpus, int cpu_size,
                                 int (*callback)(struct tep_event *, struct tep_record *, int, void *),
                                 void *callback_context);
void tracefs_iterate_stop(struct tracefs_instance *instance);
int tracefs_follow_event(struct tep_handle *tep, struct tracefs_instance *instance,
                          const char *system, const char *event_name,
                          int (*callback)(struct tep_event *,
                                          struct tep_record *,
                                          int, void *),
                          void *callback_data);
int tracefs_follow_missed_events(struct tracefs_instance *instance,
                          int (*callback)(struct tep_event *,
                                          struct tep_record *,
                                          int, void *),
                          void *callback_data);
int tracefs_follow_event_clear(struct tracefs_instance *instance,
                          const char *system, const char *event_name);
int tracefs_follow_missed_events_clear(struct tracefs_instance *instance);
int tracefs_iterate_snapshot_events(struct tep_handle *tep, struct tracefs_instance *instance,
                                 cpu_set_t *cpus, int cpu_size,
                                 int (*callback)(struct tep_event *, struct tep_record *, int, void *),
                                 void *callback_context);</code></pre><h2>DESCRIPTION</h2>
<p>Trace iterator over raw events.</p>
<p>The <b>tracefs_iterate_raw_events()</b> function will read the tracefs raw data buffers and call the specified <i>callback</i> function for every event it encounters. Events are iterated in sorted order: oldest first. An initialized <i>tep</i> handler is required (See <b>tracefs_local_events</b>(3)). If <i>instance</i> is NULL, then the toplevel tracefs buffer is used, otherwise the buffer for the corresponding <i>instance</i> is read. To filter only on a subset of CPUs, <i>cpus</i> and <i>cpu_size</i> may be set to only call <i>callback</i> with events that occurred on the CPUs specified, otherwise if <i>cpus</i> is NULL then the <i>callback</i> function will be called for all events, and <i>cpu_size</i> is ignored. The <i>callback</i> function will be called with the following parameters: A pointer to a struct tep_event that corresponds to the type of event the record is; The record representing the event; The CPU that the event occurred on; and a pointer to user specified <i>callback_context</i>. If the <i>callback</i> returns non-zero, the iteration stops.</p>
<p>The <b>tracefs_iterate_snapshot_events()</b> works the same as <b>tracefs_iterate_raw_events()</b> except that it works on the snapshot buffer.</p>
<p>Use <b>tracefs_iterate_stop()</b> to force a executing <b>tracefs_iterate_raw_events()</b> to halt. This can be called from either a callback that is called by the iterator (even though a return of non-zero will stop it), or from another thread.</p>
<p>The <b>tracefs_follow_event()</b> is used with <b>tracefs_iterate_raw_events()</b> but intead of the callback being called for every event, it is only called for the specified <i>system</i> / <i>event_name</i> given to the function. The <i>callback</i> is the same as for <b>tracefs_iterate_raw_events()</b>, and the passed in <i>callback_context</i> will be passed to the <i>callback</i> as well. Note, if it returns something other than 0, it will stop the loop before the <i>callback</i> of <b>tracefs_iterate_raw_events()</b> is called.</p>
<p>The <b>tracefs_follow_missed_events()</b> will call the <i>callback</i> when missed events are detected. It will set the <i>record</i> parameter of the callback to the record that came after the missed events and <i>event</i> will be of the type of event <i>record</i> is. <i>cpu</i> will be set to the CPU that missed the events, and <i>callback_data</i> will be the content that was passed in to the function.</p>
<p>The <b>tracefs_follow_event_clear()</b> will remove followers from <i>instance</i> that match <i>system</i> and <i>event_name</i>. If <i>system</i> and <i>event_name</i> are both NULL, then it will remove all event followers associated to <i>instance</i>. If just <i>system</i> is NULL, then it will remove all followers that follow events that match <i>event_name</i>. If just <i>event_name</i> is NULL, then it will remove all followers that are attached to events that are apart of a system that matches <i>system</i>.</p>
<p>The <b>tracefs_follow_missed_events_clear()</b> will remove all followers for missed events.</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_iterate_raw_events()</b> function returns -1 in case of an error or 0 otherwise.</p>
<p>Both <b>tracefs_follow_event_clear()</b> and <b>tracefs_follow_missed_events_clear()</b> return 0 on success and -1 on error, or if it found no followers that match and should be removed.</p> <h2>EXAMPLE</h2> <pre>#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;signal.h&gt;
struct my_struct {
        bool            stopped;
};
#define MAX_COUNT 500000
static int counter;
static int callback(struct tep_event *event, struct tep_record *record,
                    int cpu, void *data)
{
        struct my_struct *my_data = data;
        static struct trace_seq seq;
        if (counter++ &gt; MAX_COUNT) {
                my_data-&gt;stopped = true;
                return 1;
        }
        if (!seq.buffer)
                trace_seq_init(&amp;seq);
        tep_print_event(event-&gt;tep, &amp;seq, record, &quot;%16s-%-5d [%03d] %6.1000d %s: %s\n&quot;,
                        TEP_PRINT_COMM, TEP_PRINT_PID, TEP_PRINT_CPU,
                        TEP_PRINT_TIME, TEP_PRINT_NAME, TEP_PRINT_INFO);
        trace_seq_terminate(&amp;seq);
        trace_seq_do_printf(&amp;seq);
        trace_seq_reset(&amp;seq);
        return 0;
}
static int sched_callback(struct tep_event *event, struct tep_record *record,
                          int cpu, void *data)
{
        static struct tep_format_field *prev_pid;
        static struct tep_format_field *next_pid;
        unsigned long long pid;
        int this_pid = *(int *)data;
        if (!prev_pid) {
                prev_pid = tep_find_field(event, &quot;prev_pid&quot;);
                next_pid = tep_find_field(event, &quot;next_pid&quot;);
                if (!prev_pid || !next_pid) {
                        fprintf(stderr, &quot;No pid fields??\n&quot;);
                        return -1;
                }
        }
        tep_read_number_field(prev_pid, record-&gt;data, &amp;pid);
        if (pid == this_pid)
                printf(&quot;WE ARE LEAVING!\n&quot;);
        tep_read_number_field(next_pid, record-&gt;data, &amp;pid);
        if (pid == this_pid)
                printf(&quot;WE ARE ARRIVING!\n&quot;);
        return 0;
}
static int missed_callback(struct tep_event *event, struct tep_record *record,
                           int cpu, void *data)
{
        printf(&quot;OOPS! cpu %d dropped &quot;, cpu);
        if (record-&gt;missed_events &gt; 0)
                printf(&quot;%lld &quot;, record-&gt;missed_events);
        printf(&quot;events\n&quot;);
        return 0;
}
static struct tracefs_instance *instance;
static struct my_struct my_data;
static void sig(int s)
{
        tracefs_iterate_stop(instance);
        my_data.stopped = true;
}
int main (int argc, char **argv, char **env)
{
        struct tep_handle *tep;
        int this_pid = getpid();
        instance = tracefs_instance_create(&quot;my-buffer&quot;);
        if (!instance)
                return -1;
        signal(SIGINT, sig);
        tracefs_event_enable(instance, NULL, NULL);
        sleep(1);
        tracefs_event_disable(instance, NULL, NULL);
        tep = tracefs_local_events(NULL);
        tep_load_plugins(tep);
        tracefs_follow_missed_events(instance, missed_callback, NULL);
        tracefs_follow_event(tep, instance, &quot;sched&quot;, &quot;sched_switch&quot;, sched_callback, &amp;this_pid);
        tracefs_iterate_raw_events(tep, instance, NULL, 0, callback, &amp;my_data);
        /* Note, the clear here is to show how to clear all followers
         * in case tracefs_iterate_raw_events() is called again, but
         * does not want to include the followers. It's not needed
         * here because tracefs_instance_free() will clean them up.
         */
        tracefs_follow_event_clear(instance, NULL, NULL);
        tracefs_follow_missed_events_clear(instance);
        tracefs_instance_destroy(instance);
        tracefs_instance_free(instance);
        if (my_data.stopped) {
                if (counter &gt; MAX_COUNT)
                        printf(&quot;Finished max count\n&quot;);
                else
                        printf(&quot;Finished via signal\n&quot;);
        }
        return 0;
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
