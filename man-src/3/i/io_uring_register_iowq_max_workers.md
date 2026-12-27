---
title: "io_uring_register_iowq_max_workers(3)"
name: "io_uring_register_iowq_max_workers"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_iowq_max_workers/"
description: "io_uring_register_iowq_max_workers – modify the maximum allowed async workers"
---

<p>io_uring_register_iowq_max_workers – modify the maximum allowed async workers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_iowq_max_workers(struct io_uring *ring,
                                       unsigned int *values);</code></pre><h2>DESCRIPTION</h2>
<p>io_uring async workers are split into two types:</p>
<dl> 
<dt><b>Bounded</b></dt> 
<dd>These workers have a bounded execution time. Examples of that are filesystem reads, which normally complete in a relatively short amount of time. In case of disk failures, they are still bounded by a timeout operation that will abort them if exceeded.</dd> 
<dt><b>Unbounded</b></dt> 
<dd>Work items here may take an indefinite amount of time to complete. Examples include doing IO to sockets, pipes, or any other non-regular type of file.  </dd>
</dl>
<p>By default, the amount of bounded IO workers is limited to how many SQ entries the ring was setup with, or 4 times the number of online CPUs in the system, whichever is smaller. Unbounded workers are only limited by the process task limit, as indicated by the rlimit <b>RLIMIT_NPROC</b> limit.</p>
<p>This can be modified by calling <b>io_uring_register_iowq_max_workers</b> with <i>ring</i> set to the ring in question, and <i>values</i> pointing to an array of two values. The first element should contain the number of desired bounded workers, and the second element should contain the number of desired unbounded workers. These are both maximum values, io_uring will not maintain a high count of idle workers, they are reaped when they are not necessary anymore.</p>
<p>If called with both values set to 0, the existing values are returned.</p>
 <h2>RETURN VALUE</h2>
<p>Returns <b>0</b> on success, with <i>values</i> containing the previous values for the settings. On error, any of the following may be returned.</p>
<dl> 
<dt><b>-EFAULT</b></dt> 
<dd>The kernel was unable to copy the memory pointer to by <i>values</i> as it was invalid.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd><i>values</i> was <b>NULL</b> or the new values exceeded the maximum allowed value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
