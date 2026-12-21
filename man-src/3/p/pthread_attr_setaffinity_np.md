---
title: "pthread_attr_setaffinity_np(3)"
name: "pthread_attr_setaffinity_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_setaffinity_np/"
description: "pthread_attr_setaffinity_np, pthread_attr_getaffinity_np – set/get CPU affinity attribute in thread attributes object"
---

<p>pthread_attr_setaffinity_np, pthread_attr_getaffinity_np – set/get CPU affinity attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
int pthread_attr_setaffinity_np(pthread_attr_t *attr,
                   size_t cpusetsize, const cpu_set_t *cpuset);
int pthread_attr_getaffinity_np(const pthread_attr_t *attr,
                   size_t cpusetsize, cpu_set_t *cpuset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setaffinity_np</b>() function sets the CPU affinity mask attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>cpuset</i>. This attribute determines the CPU affinity mask of a thread created using the thread attributes object <i>attr</i>.</p>
<p>The <b>pthread_attr_getaffinity_np</b>() function returns the CPU affinity mask attribute of the thread attributes object referred to by <i>attr</i> in the buffer pointed to by <i>cpuset</i>.</p>
<p>The argument <i>cpusetsize</i> is the length (in bytes) of the buffer pointed to by <i>cpuset</i>. Typically, this argument would be specified as <i>sizeof(cpu_set_t)</i>.</p>
<p>For more details on CPU affinity masks, see <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2). For a description of a set of macros that can be used to manipulate and inspect CPU sets, see <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pthread_attr_setaffinity_np</b>()) <i>cpuset</i> specified a CPU that was outside the set supported by the kernel. (The kernel configuration option <b>CONFIG_NR_CPUS</b> defines the range of the set supported by the kernel data type used to represent CPU sets.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pthread_attr_getaffinity_np</b>()) A CPU in the affinity mask of the thread attributes object referred to by <i>attr</i> lies outside the range specified by <i>cpusetsize</i> (i.e., <i>cpuset</i>/<i>cpusetsize</i> is too small).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>(<b>pthread_attr_setaffinity_np</b>()) Could not allocate memory.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setaffinity_np (), pthread_attr_getaffinity_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.3.4.</p> <h2>NOTES</h2>
<p>In glibc 2.3.3 only, versions of these functions were provided that did not have a <i>cpusetsize</i> argument. Instead the CPU set size given to the underlying system calls was always <i>sizeof(cpu_set_t)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setaffinity_np/">pthread_setaffinity_np</a></b>(3), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
