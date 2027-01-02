---
title: "tracefs_instance_tracers(3)"
name: "tracefs_instance_tracers"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_tracers/"
description: "tracefs_instance_tracers, tracefs_tracer_set, tracefs_tracer_clear – Enable or disable a tracer in an instance or the top level"
---

<p>tracefs_instance_tracers, tracefs_tracer_set, tracefs_tracer_clear – Enable or disable a tracer in an instance or the top level</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
char ** tracefs_instance_tracers(struct tracefs_instance *instance);
int tracefs_tracer_set(struct tracefs_instance *instance, enum tracefs_tracers tracer);
int tracefs_tracer_set(struct tracefs_instance *instance, enum tracefs_tracers tracer, const char *name);
int tracefs_tracer_clear(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p><b>tracefs_instance_tracers</b> will return a list of available tracers for a given <i>instance</i> (note, an instance may not have the same set of available tracers as the top level). If <i>instance</i> is NULL, then the list of available tracers returned will be for the top level.</p>
<p><b>tracefs_tracer_set</b> enables a tracer in the given instance, defined by the <i>instance</i> parameter. If <i>instance</i> is NULL, then the top level instance is changed. If <i>tracer</i> is set to <b>TRACFES_TRACER_CUSTOM</b> then a <i>name</i> string must be passed in as the third parameter, and that is written into the instance to enable the tracer with that name. This is useful for newer or custom kernels that contain tracers that are not yet identified by the tracefs_tracers enum.</p>
<p><b>tracefs_tracer_clear</b> disables the tracer for the given instance defined by the <i>instance</i> variable, or the top level instance if it is NULL. This is the same as calling <b>tracefs_tracer_set</b> with TRACEFS_TRACER_NOP as the <i>tracer</i> parameter.</p> <h2>TRACEFS_TRACER ENUMS</h2>
<p>The currently defined enums that are accepted are:</p>
<p><b>TRACEFS_TRACER_NOP</b> : This is the idle tracer, which does nothing and is used to clear any active tracer.</p>
<p><b>TRACEFS_TRACER_FUNCTION</b> : Enables most functions in the kernel to be traced.</p>
<p><b>TRACEFS_TRACER_FUNCTION_GRAPH</b> : Enables most functions in the kernel to be traced as well as the return of the function.</p>
<p><b>TRACEFS_TRACER_IRQSOFF</b> : Tracers the latency of interrupts disabled.</p>
<p><b>TRACEFS_TRACER_PREEMPTOFF</b> : Tracers the latency of preemption disabled (the time in the kernel that tasks can not be scheduled from the CPU).</p>
<p><b>TRACEFS_TRACER_PREEMPTIRQSOFF</b> : Traces the combined total latency of when interrupts are disabled as well as when preemption is disabled.</p>
<p><b>TRACEFS_TRACER_WAKEUP</b> : Traces the latency of when the highest priority task takes to wake up.</p>
<p><b>TRACEFS_TRACER_WAKEUP_RT</b> : Traces the latency of when the highest priority real-time task takes to wake up. All other tasks are ignored.</p>
<p><b>TRACEFS_TRACER_WAKEUP_DL</b> : Traces the latency of when the highest priority DEADLINE task takes to wake up. All other tasks are ignored.</p>
<p><b>TRACEFS_TRACER_MMIOTRACE</b> : Traces the interaction of devices with the kernel.</p>
<p><b>TRACEFS_TRACER_HWLAT</b> : Detects latency caused by the hardware that is outside the scope of the kernel.</p>
<p><b>TRACEFS_TRACER_BRANCH</b> : Traces when likely or unlikely branches are taken.</p>
<p><b>TRACEFS_TRACER_BLOCK</b> : Special tracer for the block devices.</p>
<p>Note that the above tracers may not be available in the kernel and <b>tracefs_tracer_set()</b> will return an error with errno set to ENODEV, if the kernel does not support the <i>tracer</i> option, or the custom one if TRACEFS_TRACER_CUSTOM is used.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error.</p> <h2>ERRORS</h2>
<p><b>tracefs_tracer_set</b>() can fail with the following errors:</p>
<p><b>EINVAL</b> The <i>tracer</i> parameter is outside the scope of what is defined.</p>
<p><b>ENOMEM</b> Memory allocation error.</p>
<p><b>ENOENT</b> Tracers are not supported on the running kernel.</p>
<p><b>ENODEV</b> The specified tracer is not supported on the running kernel.</p>
<p>Other errors may also happen caused by internal system calls.</p> <h2>EXAMPLE</h2> <pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;getopt.h&gt;
#include &lt;errno.h&gt;
#include &lt;tracefs.h&gt;
int main(int argc, char *argv[])
{
        struct tracefs_instance *inst = NULL;
        enum tracefs_tracers t = TRACEFS_TRACER_NOP;
        const char *cust = NULL;
        const char *buf = NULL;
        char **tracers;
        int ret;
        int ch;
        int i;
        while ((ch = getopt(argc, argv, &quot;nfgiwdc:B:&quot;)) &gt; 0) {
                switch (ch) {
                case 'f': t = TRACEFS_TRACER_FUNCTION; break;
                case 'g': t = TRACEFS_TRACER_FUNCTION_GRAPH; break;
                case 'i': t = TRACEFS_TRACER_PREEMPTIRQSOFF; break;
                case 'w': t = TRACEFS_TRACER_WAKEUP_RT; break;
                case 'd': t = TRACEFS_TRACER_WAKEUP_DL; break;
                case 'c':
                        t = TRACEFS_TRACER_CUSTOM;
                        cust = optarg;
                        break;
                case 'B':
                        buf = optarg;
                        break;
                case 'n':
                        /* nop */
                        break;
                default:
                        printf(&quot;Unknow arg %c\n&quot;, ch);
                        exit(-1);
                }
        }
        if (buf) {
                inst = tracefs_instance_create(buf);
                if (!inst) {
                        printf(&quot;failed to create instance\n&quot;);
                        exit(-1);
                }
        }
        if (t == TRACEFS_TRACER_CUSTOM)
                ret = tracefs_tracer_set(inst, t, cust);
        else
                ret = tracefs_tracer_set(inst, t);
        if (ret &lt; 0) {
                if (errno == ENODEV) {
                        if (cust)
                                printf(&quot;Tracer '%s' not supported by kernel\n&quot;, cust);
                        else
                                printf(&quot;Tracer not supported by kernel\n&quot;);
                        tracers = tracefs_instance_tracers(inst);
                        printf(&quot;Available tracers:&quot;);
                        for (i = 0; tracers &amp;&amp; tracers[i]; i++)
                                printf(&quot; %s&quot;, tracers[i]);
                        tracefs_list_free(tracers);
                        printf(&quot;\n&quot;);
                } else
                        perror(&quot;Error&quot;);
                if (inst) {
                        tracefs_instance_destroy(inst);
                        tracefs_instance_free(inst);
                }
                exit(-1);
        }
        tracefs_instance_free(inst);
        exit(0);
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
