---
title: "tracefs_kretprobe_alloc(3)"
name: "tracefs_kretprobe_alloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_kretprobe_alloc/"
description: "tracefs_kprobe_alloc, tracefs_kretprobe_alloc, tracefs_kprobe_raw, tracefs_kretprobe_raw, tracefs_kprobe_destroy – Allocate, get, create, and remove kprobes"
---

<p>tracefs_kprobe_alloc, tracefs_kretprobe_alloc, tracefs_kprobe_raw, tracefs_kretprobe_raw, tracefs_kprobe_destroy – Allocate, get, create, and remove kprobes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
struct tracefs_dynevent *
tracefs_kprobe_alloc(const char *system, const char *event,
                       const char *addr, const char *format);
struct tracefs_dynevent *
tracefs_kretprobe_alloc(const char *system, const char *event,
                          const char *addr, const char *format, unsigned int max);
int tracefs_kprobe_raw(const char *system, const char *event,
                         const char *addr, const char *format);
int tracefs_kretprobe_raw(const char *system, const char *event,
                            const char *addr, const char *format);
int tracefs_kprobe_destroy(const char *system, const char *event,
                           const char *addr, const char *format, bool force);</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_kprobe_alloc</b>() allocates a new kprobe context. The kbrobe is not configured in the system. The kprobe can be added to the system by passing in the returned descriptor into <b>tracefs_dynevent_create(3)</b>. The new kprobe will be in the <i>system</i> group (or kprobes if <i>system</i> is NULL) and have the name of <i>event</i> (or <i>addr</i> if <i>event</i> is NULL). The kprobe will be inserted to <i>addr</i> (function name, with or without offset, or a address), and the <i>format</i> will define the format of the kprobe. See the Linux documentation file under: Documentation/trace/kprobetrace.rst</p>
<p><b>tracefs_kretprobe_alloc</b>() is the same as <b>tracefs_kprobe_alloc</b>, but allocates context for kretprobe. It has one additional parameter, which is optional, <i>max</i> - maxactive count. See description of kretprobes in the Documentation/trace/kprobetrace.rst file.</p>
<p><b>tracefs_kprobe_raw</b>() will create a kprobe event. If <i>system</i> is NULL, then the default &quot;kprobes&quot; is used for the group (event system). Otherwise if <i>system</i> is specified then the kprobe will be created under the group by that name. The <i>event</i> is the name of the kprobe event to create. The <i>addr</i> can be a function, a function and offset, or a kernel address. This is where the location of the kprobe will be inserted in the kernel. The <i>format</i> is the kprobe format as specified as FETCHARGS in the Linux kernel source in the Documentation/trace/kprobetrace.rst document.</p>
<p><b>tracefs_kretprobe_raw</b>() is the same as <b>tracefs_kprobe_raw()</b>, except that it creates a kretprobe instead of a kprobe. The difference is also described in the Linux kernel source in the Documentation/trace/kprobetrace.rst file.</p>
<p><b>tracefs_kprobe_destroy</b>() will destroy a specific kprobe or kretprobe created by <b>tracefs_kprobe_raw</b>() or <b>tracefs_kretprobe_raw</b>() with the same parameters.</p> <h2>RETURN VALUE</h2>
<p><b>tracefs_kprobe_raw</b>() and <b>tracefs_kretprobe_raw</b>() return 0 on success, or -1 on error. If a parsing error occurs on <b>tracefs_kprobe_raw</b>() or <b>tracefs_kretprobe_raw</b>() then <b>tracefs_error_last</b>(3) may be used to retrieve the error message explaining the parsing issue.</p>
<p>The <b>tracefs_kprobe_alloc</b>() and <b>tracefs_kretprobe_alloc</b>() APIs return a pointer to an allocated tracefs_dynevent structure, describing the probe. This pointer must be freed by <b>tracefs_dynevent_free</b>(3). Note, this only allocates a descriptor representing the kprobe. It does not modify the running system.</p>
<p>The <b>tracefs_kprobe_destroy</b>() returns 0 on success or -1 on error if it was not able to successful destory (or find) the kprobe or kretprobe.</p> <h2>ERRORS</h2>
<p>The following errors are for all the above calls:</p>
<p><b>EPERM</b> Not run as root user</p>
<p><b>ENODEV</b> Kprobe events are not configured for the running kernel.</p>
<p><b>ENOMEM</b> Memory allocation error.</p>
<p><b>tracefs_kprobe_raw</b>(), <b>tracefs_kretprobe_raw</b>(), <b>tracefs_kprobe_alloc</b>(), and <b>tracefs_kretprobe_alloc</b>() can fail with the following errors:</p>
<p><b>EBADMSG</b> if <i>addr</i> is NULL.</p>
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
enum kprobe_type {
        KPROBE,
        KRETPROBE,
};
static void __kprobe_create(enum kprobe_type type, const char *event,
                            const char *addr, const char *fmt)
{
        char *err;
        int r;
        if (type == KPROBE)
                r = tracefs_kprobe_raw(mykprobe, event, addr, fmt);
        else
                r = tracefs_kretprobe_raw(mykprobe, event, addr, fmt);
        if (r &lt; 0) {
                err = tracefs_error_last(NULL);
                perror(&quot;Failed to create kprobe:&quot;);
                if (err &amp;&amp; strlen(err))
                        fprintf(stderr, &quot;%s\n&quot;, err);
        }
}
static void kprobe_create(const char *event, const char *addr,
                          const char *fmt)
{
        __kprobe_create(KPROBE, event, addr, fmt);
}
static void kretprobe_create(const char *event, const char *addr,
                             const char *fmt)
{
        __kprobe_create(KRETPROBE, event, addr, fmt);
}
int main (int argc, char **argv, char **env)
{
        struct tracefs_instance *instance;
        struct tep_handle *tep;
        const char *sysnames[] = { mykprobe, NULL };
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
        kprobe_create(&quot;open&quot;, &quot;do_sys_openat2&quot;,
                      &quot;file=+0($arg2):ustring flags=+0($arg3):x64 mode=+8($arg3):x64\n&quot;);
        kretprobe_create(&quot;openret&quot;, &quot;do_sys_openat2&quot;, &quot;ret=%ax&quot;);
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
        tracefs_instance_destroy(instance);
        tep_free(tep);
        return 0;
}</pre> <h2>FILES</h2> <pre><b>tracefs.h</b>
        Header file to include in order to have access to the library APIs.
<b>-ltracefs</b>
        Linker switch to add when building a program that uses the library.</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libtracefs/">libtracefs</a></b>(3), <b>libtraceevent</b>(3), <b><a href="/docs/linux/man/1-trace-cmd/">trace-cmd</a></b>(1)</p> <h2>AUTHOR</h2> <pre><b>Steven Rostedt</b> &lt;<b>rostedt@goodmis.org</b>[1]&gt;
<b>Tzvetomir Stoyanov</b> &lt;<b>tz.stoyanov@gmail.com</b>[2]&gt;
<b>sameeruddin shaik</b> &lt;<b>sameeruddin.shaik8@gmail.com</b>[3]&gt;</pre> <h2>REPORTING BUGS</h2>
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
<dd>sameeruddin.shaik8@gmail.com</dd>
</dl>
<p>mailto:sameeruddin.shaik8@gmail.com</p>
<dl> 
<dt> 4.</dt> 
<dd>linux-trace-devel@vger.kernel.org</dd>
</dl>
<p>mailto:linux-trace-devel@vger.kernel.org</p>
