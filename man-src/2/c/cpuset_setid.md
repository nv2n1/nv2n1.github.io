---
title: "cpuset_setid(2)"
name: "cpuset_setid"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cpuset_setid/"
description: "cpuset, cpuset_getid, cpuset_setid – manage CPU affinity sets"
---

<p><code>cpuset</code>, <code>cpuset_getid</code>, <code>cpuset_setid</code> – manage CPU affinity sets</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/cpuset.h&gt;
int
cpuset(cpusetid_t *setid);
int
cpuset_setid(cpuwhich_t which, id_t id, cpusetid_t setid);
int
cpuset_getid(cpulevel_t level, cpuwhich_t which, id_t id, cpusetid_t *setid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cpuset</code> family of system calls allow applications to control sets of processors and memory domains and assign processes and threads to these sets. Processor sets contain lists of CPUs and domains that members may run on and exist only as long as some process is a member of the set. All processes in the system have an assigned set. The default set for all processes in the system is the set numbered 1. Threads belong to the same set as the process which contains them, however, they may further restrict their set with the anonymous per-thread mask to bind to a specific CPU or subset of CPUs and memory domains.</p>
<p>Sets are referenced by a number of type <var>cpuset_id_t</var>. Each thread has a root set, an assigned set, and an anonymous mask. Only the root and assigned sets are numbered. The root set is the set of all CPUs and memory domains available in the system or in the system partition the thread is running in. The assigned set is a subset of the root set and is administratively assignable on a per-process basis. Many processes and threads may be members of a numbered set.</p>
<p>The anonymous set is a further thread-specific refinement on the assigned set. It is intended that administrators will manipulate numbered sets using cpuset(1) while application developers will manipulate anonymous sets using cpuset_setaffinity(2) and cpuset_setdomain(2).</p>
<p>To select the correct set a value of type <var>cpulevel_t</var> is used. The following values for <var>level</var> are supported:</p>
<table> <tr> <td><code>CPU_LEVEL_ROOT</code></td> <td>Root set</td> </tr> <tr> <td><code>CPU_LEVEL_CPUSET</code></td> <td>Assigned set</td> </tr> <tr> <td><code>CPU_LEVEL_WHICH</code></td> <td>Set specified by which argument</td> </tr>
</table>
<p>The <var>which</var> argument determines how the value of <var>id</var> is interpreted and is of type <var>cpuwhich_t</var>. The <var>which</var> argument may have the following values:</p>
<table> <tr> <td><code>CPU_WHICH_TID</code></td> <td>id is lwpid_t (thread id)</td> </tr> <tr> <td><code>CPU_WHICH_PID</code></td> <td>id is pid_t (process id)</td> </tr> <tr> <td><code>CPU_WHICH_JAIL</code></td> <td>id is jid (jail id)</td> </tr> <tr> <td><code>CPU_WHICH_CPUSET</code></td> <td>id is a cpusetid_t (cpuset id)</td> </tr> <tr> <td><code>CPU_WHICH_IRQ</code></td> <td>id is an irq number</td> </tr> <tr> <td><code>CPU_WHICH_INTRHANDLER</code></td> <td>id is an irq number for an interrupt handler</td> </tr> <tr> <td><code>CPU_WHICH_ITHREAD</code></td> <td>id is an irq number for an ithread</td> </tr> <tr> <td><code>CPU_WHICH_DOMAIN</code></td> <td>id is a NUMA domain</td> </tr>
</table>
<p>An <var>id</var> of '-1' may be used with a <var>which</var> of <code>CPU_WHICH_TID</code>, <code>CPU_WHICH_PID</code>, or <code>CPU_WHICH_CPUSET</code> to mean the current thread, process, or current thread's cpuset. All cpuset syscalls allow this usage.</p>
<p>A <var>level</var> argument of <code>CPU_LEVEL_WHICH</code> combined with a <var>which</var> argument other than <code>CPU_WHICH_CPUSET</code> refers to the anonymous mask of the object. This mask does not have an id and may only be manipulated with cpuset_setaffinity(2).</p>
<p><code>cpuset</code>() creates a new set containing the same CPUs as the root set of the current process and stores its id in the space provided by <var>setid</var>. On successful completion the calling process joins the set and is the only member. Children inherit this set after a call to <a href="/docs/linux/man/2-fork/">fork</a>(2).</p>
<p><code>cpuset_setid</code>() attempts to set the id of the object specified by the <var>which</var> argument. Currently <code>CPU_WHICH_PID</code> is the only acceptable value for which as threads do not have an id distinct from their process and the API does not permit changing the id of an existing set. Upon successful completion all of the threads in the target process will be running on CPUs permitted by the set.</p>
<p><code>cpuset_getid</code>() retrieves a set id from the object indicated by <var>which</var> and stores it in the space pointed to by <var>setid</var>. The retrieved id may be that of either the root or assigned set depending on the value of <var>level</var>. <var>level</var> should be <code>CPU_LEVEL_CPUSET</code> or <code>CPU_LEVEL_ROOT</code> to get the set id from the process or thread specified by the <var>id</var> argument. Specifying <code>CPU_LEVEL_WHICH</code> with a process or thread is unsupported since this references the unnumbered anonymous mask.</p>
<p>The actual contents of the sets may be retrieved or manipulated using cpuset_getaffinity(2), cpuset_setaffinity(2), cpuset_getdomain(2), and cpuset_setdomain(2). See those manual pages for more detail.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following error codes may be set in <var>errno</var>:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>which</var> or <var>level</var> argument was not a valid value.</dd> 
<dt>[<code>EDEADLK</code>]</dt> 
<dd>The <code>cpuset_setid</code>() call would leave a thread without a valid CPU to run on because the set does not overlap with the thread's anonymous mask.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The setid pointer passed to <code>cpuset_getid</code>() or <code>cpuset</code>() was invalid.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The object specified by the <var>id</var> and <var>which</var> arguments could not be found.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The calling process did not have the credentials required to complete the operation.</dd> 
<dt>[<code>ENFILE</code>]</dt> 
<dd>There was no free <var>cpusetid_t</var> for allocation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cpuset(1), cpuset_getaffinity(2), cpuset_setaffinity(2), cpuset_getdomain(2), cpuset_setdomain(2), pthread_affinity_np(3), pthread_attr_affinity_np(3), cpuset(9)</p> <h2>HISTORY</h2>
<p>The <code>cpuset</code> family of system calls first appeared in FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>Jeffrey Roberson &lt;<a href="mailto:jeff@FreeBSD.org">jeff@FreeBSD.org</a>&gt;</p>
