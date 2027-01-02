---
title: "tracefs_dynevent_destroy_all(3)"
name: "tracefs_dynevent_destroy_all"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_dynevent_destroy_all/"
description: "tracefs_dynevent_destroy_all – Create, destroy, free and get dynamic events."
---

<p>tracefs_dynevent_create, tracefs_dynevent_destroy, tracefs_dynevent_destroy_all, tracefs_dynevent_free, tracefs_dynevent_list_free, tracefs_dynevent_get, tracefs_dynevent_get_all, tracefs_dynevent_info, tracefs_dynevent_get_event - Create, destroy, free and get dynamic events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_dynevent;
enum tracefs_dynevent_type;
int tracefs_dynevent_create(struct tracefs_dynevent *devent);
int tracefs_dynevent_destroy(struct tracefs_dynevent *devent, bool force);
int tracefs_dynevent_destroy_all(unsigned int types, bool force);
void tracefs_dynevent_free(struct tracefs_dynevent *devent);
void tracefs_dynevent_list_free(struct tracefs_dynevent **events);
struct tracefs_dynevent *tracefs_dynevent_get(enum tracefs_dynevent_type type, const char *system, const char *event);
struct tracefs_dynevent **tracefs_dynevent_get_all(unsigned int types, const char *system);
enum tracefs_dynevent_type tracefs_dynevent_info(struct tracefs_dynevent *dynevent, char **system, char **event, char **prefix, char **addr, char **format);
struct tep_event *tracefs_dynevent_get_event(struct tep_handle *tep, struct tracefs_dynevent *dynevent);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tracefs_dynevent_create</b>() function creates dynamic event <i>devent</i> in the system.</p>
<p>The <b>tracefs_dynevent_destroy</b>() function removes dynamic event <i>devent</i> from the system. If <i>force</i> is true, the function will attempt to disable all events in all trace instances, before removing the dynamic event. The <i>devent</i> context is not freed, use <b>tracefs_dynevent_free</b>() to free it.</p>
<p>The <b>tracefs_dynevent_destroy_all</b>() function removes all dynamic events of given types from the system. The <i>types</i> parameter is a type of specific dynamic event, or a bitmask of dynamic events types <b>tracefs_dynevent_type</b>, that will be removed. If <i>types</i> is 0, dynamic events from all types will be removed. If <i>force</i> is true, the function will attempt to disable all events in all trace instances, before removing the dynamic events.</p>
<p>The <b>tracefs_dynevent_get</b>() function allocates and returns a single instance of a dynamic event that matches the given <b>type</b>, <b>system</b> and <b>event</b> that is passed to it. NULL is returned if there is no match. The returned event is what is found in the system, and must be freed with <b>tracefs_dynevent_free</b>(). If <b>system</b> is NULL, then the first <b>event</b> of any system of the given type that has the name of <b>event</b> will be returned.</p>
<p>The <b>tracefs_dynevent_get_all</b>() function allocates and returns an array of pointers to dynamic events of given types that exist in the system. The last element of the array is a NULL pointer. The array must be freed with <b>tracefs_dynevent_list_free</b>(). If there are no events a NULL pointer is returned. The <i>types</i> parameter is a type of specific dynamic event, or a bitmask of dynamic events types <b>tracefs_dynevent_type</b>, that will be retrieved. If <i>types</i> is 0, dynamic events from all types will be retrieved.</p>
<p>The <b>tracefs_dynevent_free</b>() function frees a dynamic event context <i>devent</i>.</p>
<p>The <b>tracefs_dynevent_list_free</b>() function frees an array of pointers to dynamic event, returned by <b>tracefs_dynevent_get_all()</b> API.</p>
<p>The <b>tracefs_dynevent_info</b>() function returns the type and information of a given dynamic event <i>dynevent</i>. If any of the <i>system</i>, <i>event</i>, <i>prefix</i>, <i>addr</i> or <i>format</i> arguments are not NULL, then strings are allocated and returned back via these arguments. The <i>system</i> and <i>event</i> holds the system and the name of the dynamic event. If <i>prefix</i> is non NULL, then it will hold an allocated string that holds the prefix portion of the dynamic event (the content up to the &quot;:&quot;, exluding it). If <i>addr</i> is non NULL, it will hold the address or function that the dynamic event is attached to, if relevant for this event type. If <i>format</i> is non NULL, it will hold the format string of the dynamic event. Note, that the content in <i>group</i>, <i>event</i>, <i>prefix</i>, <i>addr</i>, and <i>format</i> must be freed with <a href="/docs/linux/man/3-free/">free</a>(3) if they are set.</p>
<p>The <b>tracefs_dynevent_get_event</b>() function returns a tep event, describing the given dynamic event. The API detects any newly created or removed dynamic events. The returned pointer to tep event is controlled by @tep and must not be freed.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_dynevent_create</b>() returns 0 on success, or -1 on error. If a parsing error occurs then <b>tracefs_error_last</b>(3) may be used to retrieve the error message explaining the parsing issue.</p>
<p><b>tracefs_dynevent_destroy</b>() and <b>tracefs_dynevent_destroy_all</b>() return 0 on success, or -1 on error. If <i>force</i> is enabled, the functions may fail on disabling the events.</p>
<p><b>tracefs_dynevent_get</b>() function returns an allocated dynamic event from the system that matches the type, system and event given.</p>
<p><b>tracefs_dynevent_get_all</b>() function returns allocated array of pointers to dynamic events, or NULL in case of an error or in case there are no events in the system. That array must be freed by <b>tracefs_dynevent_list_free</b>().</p>
<p><b>tracefs_dynevent_info</b>() returns the type of the given dynamic event or TRACEFS_DYNEVENT_UNKNOWN on error. If <i>system</i>, <i>event</i>, <i>prefix</i>, <i>addr</i>, or <i>format</i> are non NULL, they will contain allocated strings that must be freed by <a href="/docs/linux/man/3-free/">free</a>(3).</p>
<p>The <b>tracefs_dynevent_get_event</b>() function returns a pointer to a tep event or NULL in case of an error or if the requested dynamic event is missing. The returned pointer to tep event is controlled by @tep and must not be freed.</p> <h2>ERRORS</h2>
<p>The following errors are for all the above calls:</p>
<p><b>ENODEV</b> dynamic events of requested type are not configured for the running kernel.</p>
<p><b>ENOMEM</b> Memory allocation error.</p>
<p><b>tracefs_dynevent_create</b>() can fail with the following errors:</p>
<p><b>EINVAL</b> Most likely a parsing error occurred (use <b>tracefs_error_last</b>(3) to possibly see what that error was).</p>
<p>Other errors may also happen caused by internal system calls.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;tracefs.h&gt;
static struct tep_event *open_event;
static struct tep_format_field *file_field;
static struct tep_event *openret_event;
static struct tep_format_field *ret_field;
static int callback(struct tep_event *event, struct tep_record *record,
                    int cpu, void *data)
{
        struct trace_seq seq;
        trace_seq_init(&amp;seq);
        tep_print_event(event-&gt;tep, &amp;seq, record, &quot;%d-%s: &quot;, TEP_PRINT_PID, TEP_PRINT_COMM);
        if (event-&gt;id == open_event-&gt;id) {
                trace_seq_puts(&amp;seq, &quot;open file='&quot;);
                tep_print_field(&amp;seq, record-&gt;data, file_field);
                trace_seq_puts(&amp;seq, &quot;'\n&quot;);
        } else if (event-&gt;id == openret_event-&gt;id) {
                unsigned long long ret;
                tep_read_number_field(ret_field, record-&gt;data, &amp;ret);
                trace_seq_printf(&amp;seq, &quot;open ret=%lld\n&quot;, ret);
        } else {
                goto out;
        }
        trace_seq_terminate(&amp;seq);
        trace_seq_do_printf(&amp;seq);
out:
        trace_seq_destroy(&amp;seq);
        return 0;
}
static pid_t run_exec(char **argv, char **env)
{
        pid_t pid;
        pid = fork();
        if (pid)
                return pid;
        execve(argv[0], argv, env);
        perror(&quot;exec&quot;);
        exit(-1);
}
const char *mykprobe = &quot;my_kprobes&quot;;
int main (int argc, char **argv, char **env)
{
        struct tracefs_dynevent *kprobe, *kretprobe;
        const char *sysnames[] = { mykprobe, NULL };
        struct tracefs_instance *instance;
        struct tep_handle *tep;
        pid_t pid;
        if (argc &lt; 2) {
                printf(&quot;usage: %s command\n&quot;, argv[0]);
                exit(-1);
        }
        instance = tracefs_instance_create(&quot;exec_open&quot;);
        if (!instance) {
                perror(&quot;creating instance&quot;);
                exit(-1);
        }
        tracefs_dynevent_destroy_all(TRACEFS_DYNEVENT_KPROBE | TRACEFS_DYNEVENT_KRETPROBE, true);
        kprobe = tracefs_kprobe_alloc(mykprobe, &quot;open&quot;, &quot;do_sys_openat2&quot;,
                                      &quot;file=+0($arg2):ustring flags=+0($arg3):x64 mode=+8($arg3):x64\n&quot;);
        kretprobe = tracefs_kretprobe_alloc(mykprobe, &quot;openret&quot;, &quot;do_sys_openat2&quot;, &quot;ret=%ax&quot;, 0);
        if (!kprobe || !kretprobe) {
                perror(&quot;allocating dynamic events&quot;);
                exit(-1);
        }
        if (tracefs_dynevent_create(kprobe) || tracefs_dynevent_create(kretprobe)){
                char *err = tracefs_error_last(NULL);
                perror(&quot;Failed to create kprobes:&quot;);
                if (err &amp;&amp; strlen(err))
                        fprintf(stderr, &quot;%s\n&quot;, err);
                exit(-1);
        }
        tep = tracefs_local_events_system(NULL, sysnames);
        if (!tep) {
                perror(&quot;reading events&quot;);
                exit(-1);
        }
        open_event = tep_find_event_by_name(tep, mykprobe, &quot;open&quot;);
        file_field = tep_find_field(open_event, &quot;file&quot;);
        openret_event = tep_find_event_by_name(tep, mykprobe, &quot;openret&quot;);
        ret_field = tep_find_field(openret_event, &quot;ret&quot;);
        tracefs_event_enable(instance, mykprobe, NULL);
        pid = run_exec(&amp;argv[1], env);
        /* Let the child start to run */
        sched_yield();
        do {
                tracefs_load_cmdlines(NULL, tep);
                tracefs_iterate_raw_events(tep, instance, NULL, 0, callback, NULL);
        } while (waitpid(pid, NULL, WNOHANG) != pid);
        /* Will disable the events */
        tracefs_dynevent_destroy_all(TRACEFS_DYNEVENT_KPROBE | TRACEFS_DYNEVENT_KRETPROBE, true);
        tracefs_dynevent_free(kprobe);
        tracefs_dynevent_free(kretprobe);
        tracefs_instance_destroy(instance);
        tep_free(tep);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;
<b>Yordan Karadzhov</b> &lt;<b>y.karadz@gmail.com</b>[3]&gt;</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<b>linux-trace-devel@vger.kernel.org</b>[4]&gt;</p> <h2>LICENSE</h2>
<p>libtracefs is Free Software licensed under the GNU LGPL 2.1</p> <h2>RESOURCES</h2>
<p><b>https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/</b></p> <h2>COPYING</h2>
<p>Copyright (C) 2021 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
<dd>y.karadz@gmail.com</dd>
</dl>
<p>mailto:y.karadz@gmail.com</p>
<dl> 
<dt> 4.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
