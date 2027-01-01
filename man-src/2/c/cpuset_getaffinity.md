---
title: "cpuset_getaffinity(2)"
name: "cpuset_getaffinity"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cpuset_getaffinity/"
description: "cpuset_getaffinity, cpuset_setaffinity – manage CPU affinity"
---

<p><code>cpuset_getaffinity</code>, <code>cpuset_setaffinity</code> – manage CPU affinity</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/cpuset.h&gt;
int
cpuset_getaffinity(cpulevel_t level, cpuwhich_t which, id_t id, size_t setsize, cpuset_t *mask);
int
cpuset_setaffinity(cpulevel_t level, cpuwhich_t which, id_t id, size_t setsize, const cpuset_t *mask);</code></pre><h2>DESCRIPTION</h2>
<p><code>cpuset_getaffinity</code>() and <code>cpuset_setaffinity</code>() allow the manipulation of sets of CPUs available to processes, threads, interrupts, jails and other resources. These functions may manipulate sets of CPUs that contain many processes or per-object anonymous masks that effect only a single object.</p>
<p>The valid values for the <var>level</var> and <var>which</var> arguments are documented in cpuset(2). These arguments specify which object and which set of the object we are referring to. Not all possible combinations are valid. For example, only processes may belong to a numbered set accessed by a <var>level</var> argument of <code>CPU_LEVEL_CPUSET</code>. All resources, however, have a mask which may be manipulated with <code>CPU_LEVEL_WHICH</code>.</p>
<p>Masks of type <var>cpuset_t</var> are composed using the <code>CPU_SET</code> macros. The kernel tolerates large sets as long as all CPUs specified in the set exist. Sets smaller than the kernel uses generate an error on calls to <code>cpuset_getaffinity</code>() even if the result set would fit within the user supplied set. Calls to <code>cpuset_setaffinity</code>() tolerate small sets with no restrictions.</p>
<p>The supplied mask should have a size of <var>setsize</var> bytes. This size is usually provided by calling <code>sizeof(mask)</code> which is ultimately determined by the value of <code>CPU_SETSIZE</code> as defined in <code>&lt;sys/cpuset.h&gt;</code>.</p>
<p><code>cpuset_getaffinity</code>() retrieves the mask from the object specified by <var>level</var>, <var>which</var> and <var>id</var> and stores it in the space provided by <var>mask</var>.</p>
<p><code>cpuset_setaffinity</code>() attempts to set the mask for the object specified by <var>level</var>, <var>which</var> and <var>id</var> to the value in <var>mask</var>.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following error codes may be set in <var>errno</var>:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>level</var> or <var>which</var> argument was not a valid value.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>mask</var> argument specified when calling <code>cpuset_setaffinity</code>() was not a valid value.</dd> 
<dt>[<code>EDEADLK</code>]</dt> 
<dd>The <code>cpuset_setaffinity</code>() call would leave a thread without a valid CPU to run on because the set does not overlap with the thread's anonymous mask.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The mask pointer passed was invalid.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The object specified by the <var>id</var> and <var>which</var> arguments could not be found.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The <var>cpusetsize</var> was either preposterously large or smaller than the kernel set size.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The calling process did not have the credentials required to complete the operation.</dd> 
<dt>[<code>ECAPMODE</code>]</dt> 
<dd>The calling process attempted to act on a process other than itself, while in capability mode. See capsicum(4).</dd>
</dl> <h2>SEE ALSO</h2>
<p>capsicum(4), cpuset(1), cpuset(2), cpuset_getid(2), cpuset_setid(2), cpuset_getdomain(2), cpuset_setdomain(2), pthread_affinity_np(3), pthread_attr_affinity_np(3), cpuset(9)</p> <h2>HISTORY</h2>
<p>The <code>cpuset_getaffinity</code> family of system calls first appeared in FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>Jeffrey Roberson &lt;<a href="mailto:jeff@FreeBSD.org">jeff@FreeBSD.org</a>&gt;</p>
