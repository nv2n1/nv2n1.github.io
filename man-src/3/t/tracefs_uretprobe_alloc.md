---
title: "tracefs_uretprobe_alloc(3)"
name: "tracefs_uretprobe_alloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_uretprobe_alloc/"
description: "tracefs_uprobe_alloc, tracefs_uretprobe_alloc – Allocate new user (return) probe"
---

<p>tracefs_uprobe_alloc, tracefs_uretprobe_alloc – Allocate new user (return) probe</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_dynevent *
tracefs_uprobe_alloc(const char *system, const char *event,
                     const char *file, unsigned long long offset, const char *fetchargs)
struct tracefs_dynevent *
tracefs_uretprobe_alloc(const char *system, const char *event,
                     const char *file, unsigned long long offset, const char *fetchargs)</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_uprobe_alloc</b>() allocates a new uprobe context. It will be in the <i>system</i> group (or uprobes if <i>system</i> is NULL) and with <i>event</i> name. The uprobe will be attached to <i>offset</i> within the <i>file</i>. The list of arguments, described in <i>fetchargs</i>, will be fetched with the uprobe. The returned pointer to the user probe context must be freed with <b>tracefs_dynevent_free</b>(). The ubrobe is not configured in the system, tracefs_dynevent_* set of APIs can be used to configure it.</p>
<p>The <b>tracefs_uretprobe_alloc</b>() behaves the same as <b>tracefs_uprobe_alloc</b>(), the only difference is that it allocates context to user return probe (uretprobe).</p> <h2>RETURN VALUE</h2>
<p>The <b>tracefs_uprobe_alloc</b>() and <b>tracefs_uretprobe_alloc</b>() APIs return a pointer to an allocated tracefs_dynevent structure, describing the user probe. This pointer must be freed with <b>tracefs_dynevent_free</b>(3). Note, this only allocates a descriptor representing the uprobe. It does not modify the running system. On error NULL is returned.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;tracefs.h&gt;
static int callback(struct tep_event *event, struct tep_record *record,
                    int cpu, void *data)
{
        struct trace_seq seq;
        trace_seq_init(&amp;seq);
        tep_print_event(event-&gt;tep, &amp;seq, record, &quot;%d-%s: %s&quot;,
                        TEP_PRINT_PID, TEP_PRINT_COMM, TEP_PRINT_NAME);
        trace_seq_puts(&amp;seq, &quot;'\n&quot;);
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
const char *myprobe = &quot;my_urobes&quot;;
int main (int argc, char **argv, char **env)
{
        struct tracefs_dynevent *uprobe, *uretprobe;
        struct tep_handle *tep;
        struct tracefs_instance *instance;
        const char *sysnames[] = { myprobe, NULL };
        long addr;
        pid_t pid;
        if (argc &lt; 3) {
                printf(&quot;usage: %s file_offset command\n&quot;, argv[0]);
                exit(-1);
        }
        addr = strtol(argv[1], NULL, 0);
        instance = tracefs_instance_create(&quot;exec_open&quot;);
        if (!instance) {
                perror(&quot;creating instance&quot;);
                exit(-1);
        }
        tracefs_dynevent_destroy_all(TRACEFS_DYNEVENT_UPROBE|TRACEFS_DYNEVENT_URETPROBE, true);
        uprobe = tracefs_uprobe_alloc(myprobe, &quot;user_probe&quot;, argv[2], addr, NULL);
        uretprobe = tracefs_uretprobe_alloc(myprobe, &quot;user_retprobe&quot;, argv[2], addr, NULL);
        if (!uprobe || !uretprobe) {
                perror(&quot;allocating user probes&quot;);
                exit(-1);
        }
        if (tracefs_dynevent_create(uprobe) ||
            tracefs_dynevent_create(uretprobe)) {
                perror(&quot;creating user probes&quot;);
                exit(-1);
        }
        tep = tracefs_local_events_system(NULL, sysnames);
        if (!tep) {
                perror(&quot;reading events&quot;);
                exit(-1);
        }
        tracefs_event_enable(instance, myprobe, &quot;user_probe&quot;);
        tracefs_event_enable(instance, myprobe, &quot;user_retprobe&quot;);
        pid = run_exec(&amp;argv[2], env);
        /* Let the child start to run */
        sched_yield();
        do {
                tracefs_load_cmdlines(NULL, tep);
                tracefs_iterate_raw_events(tep, instance, NULL, 0, callback, NULL);
        } while (waitpid(pid, NULL, WNOHANG) != pid);
        /* disable and destroy the events */
        tracefs_dynevent_destroy(uprobe, true);
        tracefs_dynevent_destroy(uretprobe, true);
        tracefs_dynevent_free(uprobe);
        tracefs_dynevent_free(uretprobe);
        tracefs_instance_destroy(instance);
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
<p>Copyright (C) 2022 VMware, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).</p> <h2>NOTES</h2>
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
