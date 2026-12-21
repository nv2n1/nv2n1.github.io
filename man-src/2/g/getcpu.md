---

title: "getcpu(2)"
name: "getcpu"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getcpu/"
description: "getcpu – determine CPU and NUMA node on which the calling thread is running"
---

<p>getcpu – determine CPU and NUMA node on which the calling thread is running</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sched.h&gt;
int getcpu(unsigned int *_Nullable cpu, unsigned int *_Nullable node);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getcpu</b>() system call identifies the processor and node on which the calling thread or process is currently running and writes them into the integers pointed to by the <i>cpu</i> and <i>node</i> arguments. The processor is a unique small integer identifying a CPU. The node is a unique small identifier identifying a NUMA node. When either <i>cpu</i> or <i>node</i> is NULL nothing is written to the respective pointer.</p>
<p>The information placed in <i>cpu</i> is guaranteed to be current only at the time of the call: unless the CPU affinity has been fixed using <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), the kernel might change the CPU at any time. (Normally this does not happen because the scheduler tries to minimize movements between CPUs to keep caches hot, but it is possible.) The caller must allow for the possibility that the information returned in <i>cpu</i> and <i>node</i> is no longer current by the time the call returns.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Arguments point outside the calling process's address space.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.19 (x86-64 and i386), glibc 2.29.</p> <h3>C library/kernel differences</h3>
<p>The kernel system call has a third argument:</p>

<pre><b>int getcpu(unsigned int *</b><i>cpu</i><b>, unsigned int *</b><i>node</i><b>,</b>
<b>           struct getcpu_cache *</b><i>tcache</i><b>);</b></pre><p>The <i>tcache</i> argument is unused since Linux 2.6.24, and (when invoking the system call directly) should be specified as NULL, unless portability to Linux 2.6.23 or earlier is required.</p>
<p>In Linux 2.6.23 and earlier, if the <i>tcache</i> argument was non-NULL, then it specified a pointer to a caller-allocated buffer in thread-local storage that was used to provide a caching mechanism for <b>getcpu</b>(). Use of the cache could speed <b>getcpu</b>() calls, at the cost that there was a very small chance that the returned information would be out of date. The caching mechanism was considered to cause problems when migrating threads between CPUs, and so the argument is now ignored.</p> <h2>NOTES</h2>
<p>Linux makes a best effort to make this call as fast as possible. (On some architectures, this is done via an implementation in the <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7).) The intention of <b>getcpu</b>() is to allow programs to make optimizations with per-CPU data or for NUMA optimization.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mbind/">mbind</a></b>(2), <b><a href="/docs/linux/man/2-sched_setaffinity/">sched_setaffinity</a></b>(2), <b><a href="/docs/linux/man/2-set_mempolicy/">set_mempolicy</a></b>(2), <b><a href="/docs/linux/man/3-sched_getcpu/">sched_getcpu</a></b>(3), <b><a href="/docs/linux/man/7-cpuset/">cpuset</a></b>(7), <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7)</p>
