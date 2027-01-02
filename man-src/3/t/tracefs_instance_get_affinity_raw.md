---
title: "tracefs_instance_get_affinity_raw(3)"
name: "tracefs_instance_get_affinity_raw"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tracefs_instance_get_affinity_raw/"
description: "tracefs_instance_get_affinity_raw – Sets or retrieves the affinity for an instance or top level for what CPUs enable tracing."
---

<p>tracefs_instance_set_affinity, tracefs_instance_set_affinity_set, tracefs_instance_set_affinity_raw, tracefs_instance_get_affinity, tracefs_instance_get_affinity_set, tracefs_instance_get_affinity_raw – Sets or retrieves the affinity for an instance or top level for what CPUs enable tracing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tracefs.h&gt;
int tracefs_instance_set_affinity(struct tracefs_instance *instance, const char *cpu_str);
int tracefs_instance_set_affinity_set(struct tracefs_instance *instance, cpu_set_t *set, size_t set_size);
int tracefs_instance_set_affinity_raw(struct tracefs_instance *instance, const char *mask);
char *tracefs_instance_get_affinity(struct tracefs_instance *instance);
int tracefs_instance_get_affinity_set(struct tracefs_instance *instance, cpu_set_t *set, size_t set_size);
char *tracefs_instance_get_affinity_raw(struct tracefs_instance *instance);</code></pre><h2>DESCRIPTION</h2>
<p>These functions set or retrieve the CPU affinity that limits what CPUs will have tracing enabled for a given instance defined by the <i>instance</i> parameter. If <i>instance</i> is NULL, then the top level instance is affected.</p>
<p>The <b>tracefs_instance_set_affinity()</b> function takes a string <i>cpu_str</i> that is a list of CPUs to set the affinity for. If <i>cpu_str</i> is NULL, then all the CPUs in the system will be set. The format of <i>cpu_str</i> is a comma delimited string of decimal numbers with no spaces. A range may be specified by a hyphen.</p>
<p>For example: &quot;1,4,6-8&quot;</p>
<p>The numbers do not need to be in order except for ranges, where the second number must be equal to or greater than the first.</p>
<p>The <b>tracefs_instance_set_affinity_set()</b> function takes a CPU set defined by <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a></b>(3). The size of the set defined by <i>set_size</i> is the size in bytes of <i>set</i>. If <i>set</i> is NULL then all the CPUs on the system will be set, and <i>set_size</i> is ignored.</p>
<p>The <b>tracefs_instance_set_affinity_raw()</b> function takes a string that holds a hexidecimal bitmask, where each 32 bits is separated by a comma. For a machine with more that 32 CPUs, to set CPUS 1-10 and CPU 40:</p>
 <pre>&quot;100,000007fe&quot;</pre> <p>Where the above is a hex representation of bits 1-10 and bit 40 being set.</p>
<p>The <b>tracefs_instance_get_affinity()</b> will retrieve the affinity in a human readable form.</p>
<p>For example: &quot;1,4,6-8&quot;</p>
<p>The string returned must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p>The <b>tracefs_instance_get_affinity_set()</b> will set all the bits in the passed in cpu set (from <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a></b>(3)). Note it will not clear any bits that are already set in the set but the CPUs are not. If only the bits for the CPUs that are enabled should be set, a CPU_ZERO_S() should be performed on the set before calling this function.</p>
<p>The <b>tracefs_instance_get_affinity_raw()</b> will simply read the instance tracing_cpumask and return that string. The returned string must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>All the set functions return 0 on success and -1 on error.</p>
<p>The functions <b>tracefs_instance_get_affinity()</b> and <b>tracefs_instance_get_affinity_raw()</b> returns an allocated string that must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3), or NULL on error.</p>
<p>The function <b>tracefs_instance_get_affinity_set()</b> returns the number of CPUs that were found set, or -1 on error.</p> <h2>ERRORS</h2>
<p>The following errors are for all the above calls:</p>
<p><b>EFBIG</b> if a CPU is set that is greater than what is in the system.</p>
<p><b>EINVAL</b> One of the parameters was invalid.</p>
<p>The following errors are for <b>tracefs_instance_set_affinity</b>() and <b>tracefs_instance_set_affinity_set</b>():</p>
<p><b>ENOMEM</b> Memory allocation error.</p>
<p><b>ENODEV</b> dynamic events of requested type are not configured for the running kernel.</p>
<p>The following errors are just for <b>tracefs_instance_set_affinity</b>()</p>
<p><b>EACCES</b> The <i>cpu_str</i> was modified by another thread when processing it.</p> <h2>EXAMPLE</h2> <pre>#include &lt;sched.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;tracefs.h&gt;
int main (int argc, char **argv)
{
        struct trace_seq seq;
        cpu_set_t *set;
        size_t set_size;
        char *c;
        int cpu1;
        int cpu2;
        int i;
        c = tracefs_instance_get_affinity(NULL);
        printf(&quot;The affinity was %s\n&quot;, c);
        free(c);
        if (argc &lt; 2) {
                tracefs_instance_set_affinity(NULL, NULL);
                exit(0);
        }
        /* Show example using a set */
        if (argc == 2 &amp;&amp; !strchr(argv[1],',')) {
                cpu1 = atoi(argv[1]);
                c = strchr(argv[1], '-');
                if (c++)
                        cpu2 = atoi(c);
                else
                        cpu2 = cpu1;
                if (cpu2 &lt; cpu1) {
                        fprintf(stderr, &quot;Invalid CPU range\n&quot;);
                        exit(-1);
                }
                set = CPU_ALLOC(cpu2 + 1);
                set_size = CPU_ALLOC_SIZE(cpu2 + 1);
                CPU_ZERO_S(set_size, set);
                for ( ; cpu1 &lt;= cpu2; cpu1++)
                        CPU_SET(cpu1, set);
                tracefs_instance_set_affinity_set(NULL, set, set_size);
                CPU_FREE(set);
                exit(0);
        }
        trace_seq_init(&amp;seq);
        for (i = 1; i &lt; argc; i++) {
                if (i &gt; 1)
                        trace_seq_putc(&amp;seq, ',');
                trace_seq_puts(&amp;seq, argv[i]);
        }
        trace_seq_terminate(&amp;seq);
        tracefs_instance_set_affinity(NULL, seq.buffer);
        trace_seq_destroy(&amp;seq);
        exit(0);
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
