---
title: "tracefs_eprobe_alloc(3)"
name: "tracefs_eprobe_alloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_eprobe_alloc/"
description: "tracefs_eprobe_alloc – Allocate new event probe (eprobe)"
---

<p>tracefs_eprobe_alloc – Allocate new event probe (eprobe)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_dynevent *
tracefs_eprobe_alloc(const char *system, const char *event,
                       const char *target_system, const char *target_event,
                       const char *fetchargs);</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_eprobe_alloc</b>() allocates a new eprobe context. The ebrobe is not configured in the system. The new eprobe will be in the <i>system</i> group (or eprobes if <i>system</i> is NULL) and have the name of <i>event</i>. The eprobe will be attached to <i>target_event</i>, located in <i>target_system</i>. The list of arguments, described in <i>fetchargs</i>, will be fetched from <i>target_event</i>. The returned pointer to the event probe must be freed with <b>tracefs_dynevent_free</b>().</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_eprobe_alloc</b>() API returns a pointer to an allocated tracefs_dynevent structure, describing the event probe. This pointer must be freed by <b>tracefs_dynevent_free</b>(3). Note, this only allocates a descriptor representing the eprobe. It does not modify the running system. On error NULL is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;tracefs.h&gt;
static struct tep_event *open_event;
static struct tep_format_field *file_field;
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
        }
        trace_seq_terminate(&amp;seq);
        trace_seq_do_printf(&amp;seq);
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
const char *myprobe = &quot;my_eprobes&quot;;
int main (int argc, char **argv, char **env)
{
        struct tracefs_dynevent *eprobe;
        struct tracefs_instance *instance;
        struct tep_handle *tep;
        const char *sysnames[] = { myprobe, NULL };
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
        tracefs_dynevent_destroy_all(TRACEFS_DYNEVENT_EPROBE, true);
        eprobe = tracefs_eprobe_alloc(myprobe, &quot;sopen&quot;, &quot;syscalls&quot;, &quot;sys_enter_openat2&quot;,
                                      &quot;file=+0($filename):ustring&quot;);
        if (!eprobe) {
                perror(&quot;allocating event probe&quot;);
                exit(-1);
        }
        if (tracefs_dynevent_create(eprobe)) {
                perror(&quot;creating event probe&quot;);
                exit(-1);
        }
        tep = tracefs_local_events_system(NULL, sysnames);
        if (!tep) {
                perror(&quot;reading events&quot;);
                exit(-1);
        }
        open_event = tep_find_event_by_name(tep, myprobe, &quot;sopen&quot;);
        file_field = tep_find_field(open_event, &quot;file&quot;);
        tracefs_event_enable(instance, myprobe, &quot;sopen&quot;);
        pid = run_exec(&amp;argv[1], env);
        /* Let the child start to run */
        sched_yield();
        do {
                tracefs_load_cmdlines(NULL, tep);
                tracefs_iterate_raw_events(tep, instance, NULL, 0, callback, NULL);
        } while (waitpid(pid, NULL, WNOHANG) != pid);
        /* Will disable the events */
        tracefs_dynevent_destroy(eprobe, true);
        tracefs_dynevent_free(eprobe);
        tracefs_instance_destroy(instance);
        tep_free(tep);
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
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
