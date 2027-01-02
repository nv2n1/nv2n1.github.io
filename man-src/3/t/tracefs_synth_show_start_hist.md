---
title: "tracefs_synth_show_start_hist(3)"
name: "tracefs_synth_show_start_hist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_synth_show_start_hist/"
description: "tracefs_synth_show_start_hist – Retrieve data of synthetic events."
---

<p>tracefs_synth_echo_cmd, tracefs_synth_get_start_hist, tracefs_synth_get_name, tracefs_synth_raw_fmt, tracefs_synth_show_event, tracefs_synth_show_start_hist, tracefs_synth_show_end_hist, tracefs_synth_get_event - Retrieve data of synthetic events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_synth_echo_cmd(struct trace_seq *seq, struct tracefs_synth *synth);
struct tracefs_hist *tracefs_synth_get_start_hist(struct tracefs_synth *synth);
const char *tracefs_synth_get_name(struct tracefs_synth *synth);
int tracefs_synth_raw_fmt(struct trace_seq *seq, struct tracefs_synth *synth);
const char *tracefs_synth_show_event(struct tracefs_synth *synth);
const char *tracefs_synth_show_start_hist(struct tracefs_synth *synth);
const char *tracefs_synth_show_end_hist(struct tracefs_synth *synth);
struct tep_event *tracefs_synth_get_event(struct tep_handle *tep, struct tracefs_synth *synth);</code></pre><h2>DESCRIPTION</h2>
<p>Synthetic events are dynamic events that are created by matching two other events which triggers a synthetic event. One event is the starting event which some field is recorded, and when the second event is executed, if it has a field (or fields) that matches the starting event’s field (or fields) then it will trigger the synthetic event. The field values other than the matching fields may be passed from the starting event to the end event to perform calculations on, or to simply pass as a parameter to the synthetic event.</p>
<p>One common use case is to set &quot;sched_waking&quot; as the starting event. This event is triggered when a process is awoken. Then set &quot;sched_switch&quot; as the ending event. This event is triggered when a new task is scheduled on the CPU. By setting the &quot;common_pid&quot; of both events as the matching fields, the time between the two events is considered the wake up latency of that process. Use <b>TRACEFS_TIMESTAMP</b> as a field for both events to calculate the delta in nanoseconds, or use <b>TRACEFS_TIMESTAMP_USECS</b> as the compare fields for both events to calculate the delta in microseconds. This is used as the example below.</p>
<p>See <b>tracefs_synth_alloc</b>(3) for allocation of synthetic events, and <b>tracefs_synth_create</b>() for creating the synthetic event on the system.</p>
<p><b>tracefs_synth_echo_cmd</b>() acts like <b>tracefs_synth_create</b>(), but instead of creating the synthetic event in the system, it will write the echo commands to manually create it in the <i>seq</i> given.</p>
<p><b>tracefs_synth_get_start_hist</b>() returns a struct tracefs_hist descriptor describing the histogram used to create the synthetic event.</p>
 <pre>enum tracefs_synth_handler {
        <b>TRACEFS_SYNTH_HANDLE_MATCH</b>,
        <b>TRACEFS_SYNTH_HANDLE_MAX</b>,
        <b>TRACEFS_SYNTH_HANDLE_CHANGE</b>,
};</pre> <p><b>tracefs_synth_get_name</b>() returns the name of the synthetic event or NULL on error. The returned string belongs to the synth event object and is freed with the event by <b>tracefs_synth_free</b>().</p>
<p><b>tracefs_synth_raw_fmt</b>() writes the raw format strings (dynamic event and histograms) of the synthetic event in the <i>seq</i> given.</p>
<p><b>tracefs_synth_show_event</b>() returns the format of the dynamic event used by the synthetic event or NULL on error. The returned string belongs to the synth event object and is freed with the event by <b>tracefs_synth_free</b>().</p>
<p><b>tracefs_synth_show_start_hist</b>() returns the format of the start histogram used by the synthetic event or NULL on error. The returned string belongs to the synth event object and is freed with the event by <b>tracefs_synth_free</b>().</p>
<p><b>tracefs_synth_show_end_hist</b>() returns the format of the end histogram used by the synthetic event or NULL on error. The returned string belongs to the synth event object and is freed with the event by <b>tracefs_synth_free</b>().</p>
<p>The <b>tracefs_synth_get_event</b>() function returns a tep event, describing the given synthetic event. The API detects any newly created or removed dynamic events. The returned pointer to tep event is controlled by @tep and must not be freed.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_synth_get_name</b>(), <b>tracefs_synth_show_event</b>(), <b>tracefs_synth_show_start_hist</b>() and <b>tracefs_synth_show_end_hist</b>() return a string owned by the synth event object.</p>
<p>The <b>tracefs_synth_get_event</b>() function returns a pointer to a tep event or NULL in case of an error or if the requested synthetic event is missing. The returned pointer to tep event is controlled by @tep and must not be freed.</p>
<p>All other functions return zero on success or -1 on error.</p> <h2>ERRORS</h2>
<p>The following errors are for all the above calls:</p>
<p><b>EPERM</b> Not run as root user when required.</p>
<p><b>EINVAL</b> Either a parameter is not valid (NULL when it should not be) or a field that is not compatible for calculations.</p>
<p><b>ENODEV</b> An event or one of its fields is not found.</p>
<p><b>EBADE</b> The fields of the start and end events are not compatible for either matching or comparing.</p>
<p><b>ENOMEM</b> not enough memory is available.</p>
<p>And more errors may have happened from the system calls to the system.</p> <h2>EXAMPLE</h2>
<p>See <b>tracefs_sql</b>(3) for a more indepth use of some of this code.</p>
 <pre>#include &lt;stdlib.h&gt;
#include &lt;tracefs.h&gt;
#define start_event &quot;sched_waking&quot;
#define start_field &quot;pid&quot;
#define end_event &quot;sched_switch&quot;
#define end_field &quot;next_pid&quot;
#define match_name &quot;pid&quot;
static struct tracefs_synth *synth;
static void make_event(void)
{
        struct tep_handle *tep;
        /* Load all events from the system */
        tep = tracefs_local_events(NULL);
        /* Initialize the synthetic event */
        synth = tracefs_synth_alloc(tep, &quot;wakeup_lat&quot;,
                                    NULL, start_event,
                                    NULL, end_event,
                                    start_field, end_field,
                                    match_name);
        /* The tep is no longer needed */
        tep_free(tep);
        /* Save the &quot;prio&quot; field as &quot;prio&quot; from the start event */
        tracefs_synth_add_start_field(synth, &quot;prio&quot;, NULL);
        /* Save the &quot;next_comm&quot; as &quot;comm&quot; from the end event */
        tracefs_synth_add_end_field(synth, &quot;next_comm&quot;, &quot;comm&quot;);
        /* Save the &quot;prev_prio&quot; as &quot;prev_prio&quot; from the end event */
        tracefs_synth_add_end_field(synth, &quot;prev_prio&quot;, NULL);
        /*
         * Take a microsecond time difference between end and start
         * and record as &quot;delta&quot;
         */
        tracefs_synth_add_compare_field(synth, TRACEFS_TIMESTAMP_USECS,
                                        TRACEFS_TIMESTAMP_USECS,
                                        TRACEFS_SYNTH_DELTA_END, &quot;delta&quot;);
        /* Only record if start event &quot;prio&quot; is less than 100 */
        tracefs_synth_append_start_filter(synth, TRACEFS_FILTER_COMPARE,
                                          &quot;prio&quot;, TRACEFS_COMPARE_LT, &quot;100&quot;);
        /*
         * Only record if end event &quot;next_prio&quot; is less than 50
         * or the previous task's prio was not greater than or equal to 100.
         *   next_prio &lt; 50 || !(prev_prio &gt;= 100)
         */
        tracefs_synth_append_end_filter(synth, TRACEFS_FILTER_COMPARE,
                                        &quot;next_prio&quot;, TRACEFS_COMPARE_LT, &quot;50&quot;);
        tracefs_synth_append_end_filter(synth, TRACEFS_FILTER_OR, NULL, 0, NULL);
        tracefs_synth_append_end_filter(synth, TRACEFS_FILTER_NOT, NULL, 0, NULL);
        tracefs_synth_append_end_filter(synth, TRACEFS_FILTER_OPEN_PAREN, NULL, 0, NULL);
        tracefs_synth_append_end_filter(synth, TRACEFS_FILTER_COMPARE,
                                        &quot;prev_prio&quot;, TRACEFS_COMPARE_GE, &quot;100&quot;);
        /*
         * Note, the above only added: &quot;next_prio &lt; 50 || !(prev_prio &gt;= 100&quot;
         * That's because, when the synth is executed, the remaining close parenthesis
         * will be added. That is, the string will end up being:
         * &quot;next_prio &lt; 50 || !(prev_prio &gt;= 100)&quot; when one of tracefs_sync_create()
         * or tracefs_sync_echo_cmd() is run.
         */
}
/* Display how to create the synthetic event */
static void show_event(void)
{
        struct trace_seq s;
        trace_seq_init(&amp;s);
        tracefs_synth_echo_cmd(&amp;s, synth);
        trace_seq_terminate(&amp;s);
        trace_seq_do_printf(&amp;s);
        trace_seq_destroy(&amp;s);
}
int main (int argc, char **argv)
{
        make_event();
        if (argc &gt; 1) {
                if (!strcmp(argv[1], &quot;create&quot;)) {
                        /* Create the synthetic event */
                        tracefs_synth_create(synth);
                } else if (!strcmp(argv[1], &quot;delete&quot;)) {
                        /* Delete the synthetic event */
                        tracefs_synth_destroy(synth);
                } else {
                        printf(&quot;usage: %s [create|delete]\n&quot;, argv[0]);
                        exit(-1);
                }
        } else
                show_event();
        tracefs_synth_free(synth);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_hist_alloc</b>(3), <b>tracefs_hist_alloc_2d</b>(3), <b>tracefs_hist_alloc_nd</b>(3), <b>tracefs_hist_free</b>(3), <b>tracefs_hist_add_key</b>(3), <b>tracefs_hist_add_value</b>(3), <b>tracefs_hist_add_name</b>(3), <b>tracefs_hist_start</b>(3), <b>tracefs_hist_destory</b>(3), <b>tracefs_hist_add_sort_key</b>(3), <b>tracefs_hist_sort_key_direction</b>(3), <b>tracefs_synth_alloc</b>(3), <b>tracefs_synth_add_match_field</b>(3), <b>tracefs_synth_add_compare_field</b>(3), <b>tracefs_synth_add_start_field</b>(3), <b>tracefs_synth_add_end_field</b>(3), <b>tracefs_synth_append_start_filter</b>(3), <b>tracefs_synth_append_end_filter</b>(3), <b>tracefs_synth_free</b>(3), <b>tracefs_synth_create</b>(3), <b>tracefs_synth_destroy</b>(3), <b>tracefs_synth_complete</b>(3), <b>tracefs_synth_trace</b>(3), <b>tracefs_synth_snapshot</b>(3), <b>tracefs_synth_save</b>(3),</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;
<b>sameeruddin shaik</b> &lt;<b>sameeruddin.shaik8@gmail.com</b>[3]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[4]&gt;</p> <h2>LICENSE</h2>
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
<dd>sameeruddin.shaik8@gmail.com</dd>
</dl>
<p>mailto:sameeruddin.shaik8@gmail.com</p>
<dl> 
<dt> 4.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
