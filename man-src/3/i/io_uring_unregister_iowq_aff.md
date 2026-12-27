---
title: "io_uring_unregister_iowq_aff(3)"
name: "io_uring_unregister_iowq_aff"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_unregister_iowq_aff/"
description: "io_uring_register_iowq_aff – register async worker CPU affinities"
---

<p>io_uring_register_iowq_aff – register async worker CPU affinities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
#include &lt;liburing.h&gt;
int io_uring_register_iowq_aff(struct io_uring *ring,
                               size_t cpusz,
                               const cpu_set_t *mask);
void io_uring_unregister_iowq_aff(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_register_iowq_aff</b>(3) function registers a set of CPU affinities to be used by the io_uring async workers. By default, io_uring async workers are allowed to run on any CPU in the system. If this function is called with <i>ring</i> set to the ring in question and <i>mask</i> set to a pointer to a <b>cpu_set_t</b> value and <i>cpusz</i> set to the size of the CPU set, then async workers will only be allowed to run on the CPUs specified in the mask. Existing workers may need to hit a schedule point before they are migrated.</p>
<p>For unregistration, <b>io_uring_unregister_iowq_aff</b>(3) may be called to restore CPU affinities to the default.</p>
<p>Applications must define <b>_GNU_SOURCE</b> to obtain the definition of this helper, as <i>cpu_set_t</i> will not be defined without it.</p>
 <h2>RETURN VALUE</h2>
<p>Returns <b>0</b> on success, or any of the following values in case of error.</p>
<dl> 
<dt><b>-EFAULT</b></dt> 
<dd>The kernel was unable to copy the memory pointer to by <i>mask</i> as it was invalid.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel was unable to allocate memory for the new CPU mask.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd><i>cpusz</i> or <i>mask</i> was NULL/0, or any other value specified was invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
