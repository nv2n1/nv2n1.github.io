---
title: "pthread_getaffinity_np(3)"
name: "pthread_getaffinity_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_getaffinity_np/"
description: "pthread_setaffinity_np, pthread_getaffinity_np – set/get CPU affinity of a thread"
---

<p>pthread_setaffinity_np, pthread_getaffinity_np – set/get CPU affinity of a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;pthread.h&gt;
int pthread_setaffinity_np(pthread_t thread, size_t cpusetsize,
                           const cpu_set_t *cpuset);
int pthread_getaffinity_np(pthread_t thread, size_t cpusetsize,
                           cpu_set_t *cpuset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_setaffinity_np</b>() function sets the CPU affinity mask of the thread <i>thread</i> to the CPU set pointed to by <i>cpuset</i>. If the call is successful, and the thread is not currently running on one of the CPUs in <i>cpuset</i>, then it is migrated to one of those CPUs.</p>
<p>The <b>pthread_getaffinity_np</b>() function returns the CPU affinity mask of the thread <i>thread</i> in the buffer pointed to by <i>cpuset</i>.</p>
<p>For more details on CPU affinity masks, see <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2). For a description of a set of macros that can be used to manipulate and inspect CPU sets, see <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a></b>(3).</p>
<p>The argument <i>cpusetsize</i> is the length (in bytes) of the buffer pointed to by <i>cpuset</i>. Typically, this argument would be specified as <i>sizeof(cpu_set_t)</i>. (It may be some other value, if using the macros described in <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a></b>(3) for dynamically allocating a CPU set.)</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>A supplied memory address was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pthread_setaffinity_np</b>()) The affinity bit mask <i>mask</i> contains no processors that are currently physically on the system and permitted to the thread according to any restrictions that may be imposed by the &quot;cpuset&quot; mechanism described in <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pthread_setaffinity_np</b>()) <i>cpuset</i> specified a CPU that was outside the set supported by the kernel. (The kernel configuration option <b>CONFIG_NR_CPUS</b> defines the range of the set supported by the kernel data type used to represent CPU sets.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>pthread_getaffinity_np</b>()) <i>cpusetsize</i> is smaller than the size of the affinity mask used by the kernel.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the ID <i>thread</i> could be found.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_setaffinity_np (), pthread_getaffinity_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.3.4.</p>
<p>In glibc 2.3.3 only, versions of these functions were provided that did not have a <i>cpusetsize</i> argument. Instead the CPU set size given to the underlying system calls was always <i>sizeof(cpu_set_t)</i>.</p> <h2>NOTES</h2>
<p>After a call to <b>pthread_setaffinity_np</b>(), the set of CPUs on which the thread will actually run is the intersection of the set specified in the <i>cpuset</i> argument and the set of CPUs actually present on the system. The system may further restrict the set of CPUs on which the thread runs if the &quot;cpuset&quot; mechanism described in <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7) is being used. These restrictions on the actual set of CPUs on which the thread will run are silently imposed by the kernel.</p>
<p>These functions are implemented on top of the <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2) and <b><a href="/docs/linux/man/2-sched_getaffinity/">sched_getaffinity</a></b>(2) system calls.</p>
<p>A new thread created by <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) inherits a copy of its creator's CPU affinity mask.</p> <h2>EXAMPLES</h2>
<p>In the following program, the main thread uses <b>pthread_setaffinity_np</b>() to set its CPU affinity mask to include CPUs 0 to 7 (which may not all be available on the system), and then calls <b>pthread_getaffinity_np</b>() to check the resulting CPU affinity mask of the thread.</p>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;pthread.h&gt;
#include &lt;sched.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    int s;
    cpu_set_t cpuset;
    pthread_t thread;
    thread = pthread_self();
    /* Set affinity mask to include CPUs 0 to 7.  */
    CPU_ZERO(&amp;cpuset);
    for (size_t j = 0; j &lt; 8; j++)
        CPU_SET(j, &amp;cpuset);
    s = pthread_setaffinity_np(thread, sizeof(cpuset), &amp;cpuset);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_setaffinity_np&quot;);
    /* Check the actual affinity mask assigned to the thread.  */
    s = pthread_getaffinity_np(thread, sizeof(cpuset), &amp;cpuset);
    if (s != 0)
        errc(EXIT_FAILURE, s, &quot;pthread_getaffinity_np&quot;);
    printf(&quot;Set returned by pthread_getaffinity_np() contained:\n&quot;);
    for (size_t j = 0; j &lt; CPU_SETSIZE; j++)
        if (CPU_ISSET(j, &amp;cpuset))
            printf(&quot;    CPU %zu\n&quot;, j);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/3-cpu_set/">CPU_SET</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setaffinity_np/">pthread_attr_setaffinity_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3), <b><a href="/docs/linux/man/3-sched_getcpu/">sched_getcpu</a></b>(3), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
