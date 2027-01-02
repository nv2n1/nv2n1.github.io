---
title: "tracefs_synth_append_start_filter(3)"
name: "tracefs_synth_append_start_filter"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_synth_append_start_filter/"
description: "tracefs_synth_append_start_filter – Creation of a synthetic event descriptor"
---

<p>tracefs_synth_alloc, tracefs_synth_add_match_field, tracefs_synth_add_compare_field, tracefs_synth_add_start_field, tracefs_synth_add_end_field, tracefs_synth_append_start_filter, tracefs_synth_append_end_filter, tracefs_synth_free, - Creation of a synthetic event descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_synth *tracefs_synth_alloc(struct tep_handle *tep,
                                         const char *name,
                                         const char *start_system,
                                         const char *start_event,
                                         const char *end_system,
                                         const char *end_event,
                                         const char *start_match_field,
                                         const char *end_match_field,
                                         const char *match_name);
int tracefs_synth_add_match_field(struct tracefs_synth *synth,
                                  const char *start_match_field,
                                  const char *end_match_field,
                                  const char *name);
int tracefs_synth_add_compare_field(struct tracefs_synth *synth,
                                    const char *start_compare_field,
                                    const char *end_compare_field,
                                    enum tracefs_synth_calc calc,
                                    const char *name);
int tracefs_synth_add_start_field(struct tracefs_synth *synth,
                                  const char *start_field,
                                  const char *name);
int tracefs_synth_add_end_field(struct tracefs_synth *synth,
                                const char *end_field,
                                const char *name);
int tracefs_synth_append_start_filter(struct tracefs_synth *synth,
                                      struct tracefs_filter type,
                                      const char *field,
                                      enum tracefs_synth_compare compare,
                                      const char *val);
int tracefs_synth_append_end_filter(struct tracefs_synth *synth,
                                    struct tracefs_filter type,
                                    const char *field,
                                    enum tracefs_synth_compare compare,
                                    const char *val);
void tracefs_synth_free(struct tracefs_synth *synth);</code></pre><h2>DESCRIPTION</h2>
<p>Synthetic events are dynamic events that are created by matching two other events which triggers a synthetic event. One event is the starting event which some field is recorded, and when the second event is executed, if it has a field (or fields) that matches the starting event’s field (or fields) then it will trigger the synthetic event. The field values other than the matching fields may be passed from the starting event to the end event to perform calculations on, or to simply pass as a parameter to the synthetic event.</p>
<p>One common use case is to set &quot;sched_waking&quot; as the starting event. This event is triggered when a process is awoken. Then set &quot;sched_switch&quot; as the ending event. This event is triggered when a new task is scheduled on the CPU. By setting the &quot;common_pid&quot; of both events as the matching fields, the time between the two events is considered the wake up latency of that process. Use <b>TRACEFS_TIMESTAMP</b> as a field for both events to calculate the delta in nanoseconds, or use *TRACEFS_TIMESTAMP_USECS&quot; as the compare fields for both events to calculate the delta in microseconds. This is used as the example below.</p>
<p><b>tracefs_synth_alloc</b>() allocates and initializes a synthetic event. It does not create the synthetic event, but supplies the minimal information to do so. See <b>tracefs_synth_create</b>(3) for how to create the synthetic event in the system. It requires a <i>tep</i> handler that can be created by <b>tracefs_local_events</b>(3) for more information. The <i>name</i> holds the name of the synthetic event that will be created. The <i>start_system</i> is the name of the system for the starting event. It may be NULL and the first event with the name of <i>start_event</i> will be chosen. The <i>end_system</i> is the name of the system for theh ending event. It may be NULL and the first event with the name of <i>end_event</i> will be chosen as the ending event. If <i>match_name</i> is given, then this will be the field of the created synthetic event that holds the matching keys of the starting event’s <i>start_match_field</i> and the ending event’s <i>end_match_field</i>. If <i>match_name</i> is NULL, then it will not be recorded in the created synthetic event.</p>
<p><b>tracefs_synth_add_match_field</b>() will add a second key to match between the starting event and the ending event. If <i>name</i> is given, then the content of the matching field will be saved by this <i>name</i> in the synthetic event. The <i>start_match_field</i> is the field of the starting event to mach with the ending event’s <i>end_match_field</i>.</p>
<p><b>tracefs_synth_add_compare_field</b>() is used to compare the <i>start_compare_field</i> of the starting event with the <i>end_compare_field</i> of the ending event. The <i>name</i> must be given so that the result will be saved by the synthetic event. It makes no sense to not pass this to the synthetic event after doing the work of the compared fields, as it serves no other purpose. The <i>calc</i> parameter can be one of:</p>
<p><b>TRACEFS_SYNTH_DELTA_END</b> - calculate the difference between the content in the <i>end_compare_field</i> from the content of the <i>start_compare_field</i>.</p>
<p><i>name</i> = <i>end_compare_field</i> - <i>start_compare_field</i></p>
<p><b>TRACEFS_SYNTH_DELTA_START</b> - calculate the difference between the content in the <i>start_compare_field</i> from the content of the <i>end_compare_field</i>.</p>
<p><i>name</i> = <i>start_compare_field</i> - <i>end_compare_field</i></p>
<p><b>TRACEFS_SYNTH_ADD</b> - Add the content of the <i>start_compare_field</i> to the content of the <i>end_compare_field</i>.</p>
<p><i>name</i> = <i>start_compare_field</i> + <i>end_compare_field</i></p>
<p><b>tracefs_synth_add_start_field</b>() - Records the <i>start_field</i> of the starting event as <i>name</i> in the synthetic event. If <i>name</i> is NULL, then the name used will be the same as <i>start_field</i>.</p>
<p><b>tracefs_synth_add_end_field</b>() - Records the <i>end_field</i> of the ending event as <i>name</i> in the synthetic event. If <i>name</i> is NULL, then the name used will be the same as <i>end_field</i>.</p>
<p><b>tracefs_synth_append_start_filter</b>() creates a filter or appends to it for the starting event. Depending on <i>type</i>, it will build a string of tokens for parenthesis or logic statements, or it may add a comparison of <i>field</i> to <i>val</i> based on <i>compare</i>.</p>
<p>If <i>type</i> is: <b>TRACEFS_FILTER_COMPARE</b> - See below <b>TRACEFS_FILTER_AND</b> - Append &quot;&amp;&amp;&quot; to the filter <b>TRACEFS_FILTER_OR</b> - Append &quot;||&quot; to the filter <b>TRACEFS_FILTER_NOT</b> - Append &quot;!&quot; to the filter <b>TRACEFS_FILTER_OPEN_PAREN</b> - Append &quot;(&quot; to the filter <b>TRACEFS_FILTER_CLOSE_PAREN</b> - Append &quot;)&quot; to the filter</p>
<p><i>field</i>, <i>compare</i>, and <i>val</i> are ignored unless <i>type</i> is equal to <b>TRACEFS_FILTER_COMPARE</b>, then _compare will be used for the following:</p>
<p><b>TRACEFS_COMPARE_EQ</b> - <i>field</i> == <i>val</i></p>
<p><b>TRACEFS_COMPARE_NE</b> - <i>field</i> != <i>val</i></p>
<p><b>TRACEFS_COMPARE_GT</b> - <i>field</i> &gt; <i>val</i></p>
<p><b>TRACEFS_COMPARE_GE</b> - <i>field</i> &gt;= <i>val</i></p>
<p><b>TRACEFS_COMPARE_LT</b> - <i>field</i> &lt; <i>val</i></p>
<p><b>TRACEFS_COMPARE_LE</b> - <i>field</i> &lt;= <i>val</i></p>
<p><b>TRACEFS_COMPARE_RE</b> - <i>field</i> ~ &quot;<i>val</i>&quot; : where <i>field</i> is a string.</p>
<p><b>TRACEFS_COMPARE_AND</b> - <i>field</i> &amp; <i>val</i> : where <i>field</i> is a flags field.</p>
<p><b>tracefs_synth_append_end_filter</b>() is the same as <b>tracefs_synth_append_start_filter</b> but filters on the ending event.</p>
<p><b>tracefs_synth_free</b>() frees the allocated descriptor returned by <b>tracefs_synth_alloc</b>().</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_synth_alloc</b>() returns an allocated struct tracefs_synth descriptor on success or NULL on error.</p>
<p>All other functions that return an integer returns zero on success or -1 on error.</p> <h2>ERRORS</h2>
<p>The following errors are for all the above calls:</p>
<p><b>EPERM</b> Not run as root user when required.</p>
<p><b>EINVAL</b> Either a parameter is not valid (NULL when it should not be) or a field that is not compatible for calculations.</p>
<p><b>ENODEV</b> An event or one of its fields is not found.</p>
<p><b>EBADE</b> The fields of the start and end events are not compatible for either matching or comparing.</p>
<p><b>ENOMEM</b> not enough memory is available.</p>
<p>And more errors may have happened from the system calls to the system.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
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
<p><b>tracefs_synth_create</b>(3), <b>tracefs_synth_destroy</b>(3), <b>tracfes_synth_echo_cmd</b>(3), <b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1), <b>tracefs_hist_alloc</b>(3), <b>tracefs_hist_alloc_2d</b>(3), <b>tracefs_hist_alloc_nd</b>(3), <b>tracefs_hist_free</b>(3), <b>tracefs_hist_add_key</b>(3), <b>tracefs_hist_add_value</b>(3), <b>tracefs_hist_add_name</b>(3), <b>tracefs_hist_start</b>(3), <b>tracefs_hist_destory</b>(3), <b>tracefs_hist_add_sort_key</b>(3), <b>tracefs_hist_sort_key_direction</b>(3), <b>tracefs_synth_create</b>(3), <b>tracefs_synth_destroy</b>(3), <b>tracefs_synth_complete</b>(3), <b>tracefs_synth_trace</b>(3), <b>tracefs_synth_snapshot</b>(3), <b>tracefs_synth_save</b>(3), <b>tracefs_synth_echo_cmd</b>(3), <b>tracefs_synth_get_start_hist</b>(3), <b>tracefs_synth_get_name</b>(3), <b>tracefs_synth_raw_fmt</b>(3), <b>tracefs_synth_show_event</b>(3), <b>tracefs_synth_show_start_hist</b>(3), <b>tracefs_synth_show_end_hist</b>(3), <b>tracefs_synth_get_event</b>(3),</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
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
