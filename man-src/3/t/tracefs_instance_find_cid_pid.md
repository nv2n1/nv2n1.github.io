---
title: "tracefs_instance_find_cid_pid(3)"
name: "tracefs_instance_find_cid_pid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_find_cid_pid/"
description: "tracefs_find_cid_pid, tracefs_instance_find_cid_pid, tracefs_time_conversion – helper functions to handle tracing guests"
---

<p>tracefs_find_cid_pid, tracefs_instance_find_cid_pid, tracefs_time_conversion – helper functions to handle tracing guests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
char *tracefs_find_cid_pid(int cid);
char *tracefs_instance_find_cid_pid(struct tracefs_instance *instance, int cid);
int tracefs_time_conversion(int cpu, int *shift, int *multi, long long *offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tracefs_find_cid_pid</b>() will use tracing to follow the wakeups of connecting to the given <i>cid</i> in order to find the pid of the guest thread that belongs to the vsocket cid. It will then read the proc file system to find the thread leader, and it will return the pid of the thread leader.</p>
<p>The <b>tracefs_instance_find_cid_pid</b>() is the same as <b>tracefs_find_cid_pid</b>() but defines the instance to use to perform the tracing in. If NULL it will use the top level buffer to perform the tracing.</p>
<p>The <b>tracefs_time_conversion</b>() will return the values used by the kernel to convert the raw time stamp counter into nanoseconds for the given <i>cpu</i>. Pointers for <i>shift</i>, <i>multi</i> and <i>offset</i> can be NULL to be ignored, otherwise they are set with the shift, multiplier and offset repectively.</p> <h2>RETURN VALUE</h2>
<p>Both <b>tracefs_find_cid_pid</b>() and <b>tracefs_instance_find_cid_pid</b>() will return the pid of the guest main thread that belongs to the <i>cid</i>, or -1 on error (or not found).</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;tracefs.h&gt;
#define MAX_CID         256
static void find_cid(struct tracefs_instance *instance, int cid)
{
        int pid;
        pid = tracefs_instance_find_cid_pid(instance, cid);
        if (pid &gt;= 0)
                printf(&quot;%d\t%d\n&quot;, cid, pid);
}
static int find_cids(void)
{
        struct tracefs_instance *instance;
        char *name;
        int cid;
        int ret;
        ret = asprintf(&amp;name, &quot;vsock_find-%d\n&quot;, getpid());
        if (ret &lt; 0)
                return ret;
        instance = tracefs_instance_create(name);
        free(name);
        if (!instance)
                return -1;
        for (cid = 0; cid &lt; MAX_CID; cid++)
                find_cid(instance, cid);
        tracefs_event_disable(instance, NULL, NULL);
        tracefs_instance_destroy(instance);
        tracefs_instance_free(instance);
        return 0;
}
struct time_info {
        int             shift;
        int             multi;
};
static void show_time_conversion(void)
{
        struct time_info *tinfo;
        int cpus;
        int cpu;
        int ret;
        cpus = sysconf(_SC_NPROCESSORS_CONF);
        tinfo = calloc(cpus, sizeof(*tinfo));
        if (!tinfo)
                exit(-1);
        for (cpu = 0; cpu &lt; cpus; cpu++) {
                ret  = tracefs_time_conversion(cpu,
                                                &amp;tinfo[cpu].shift,
                                                &amp;tinfo[cpu].multi,
                                                NULL);
                if (ret)
                        break;
        }
        if (cpu != cpus) {
                if (!cpu) {
                        perror(&quot;tracefs_time_conversion&quot;);
                        exit(-1);
                }
                printf(&quot;Only read %d of %d CPUs&quot;, cpu, cpus);
                cpus = cpu + 1;
        }
        /* Check if all the shift and mult values are the same */
        for (cpu = 1; cpu &lt; cpus; cpu++) {
                if (tinfo[cpu - 1].shift != tinfo[cpu].shift)
                        break;
                if (tinfo[cpu - 1].multi != tinfo[cpu].multi)
                        break;
        }
        if (cpu == cpus) {
                printf(&quot;All cpus have:\n&quot;);
                printf(&quot; shift:  %d\n&quot;, tinfo[0].shift);
                printf(&quot; multi:  %d\n&quot;, tinfo[0].multi);
                printf(&quot;\n&quot;);
                return;
        }
        for (cpu = 0; cpu &lt; cpus; cpu++) {
                printf(&quot;CPU: %d\n&quot;, cpu);
                printf(&quot; shift:  %d\n&quot;, tinfo[cpu].shift);
                printf(&quot; multi:  %d\n&quot;, tinfo[cpu].multi);
                printf(&quot;\n&quot;);
        }
}
int main(int argc, char *argv[])
{
        show_time_conversion();
        find_cids();
        exit(0);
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
