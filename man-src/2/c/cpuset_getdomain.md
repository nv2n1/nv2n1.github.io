---
title: "cpuset_getdomain(2)"
name: "cpuset_getdomain"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cpuset_getdomain/"
description: "cpuset_getdomain, cpuset_setdomain – manage memory domain policy"
---

<p><code>cpuset_getdomain</code>, <code>cpuset_setdomain</code> – manage memory domain policy</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/domainset.h&gt;
int
cpuset_getdomain(cpulevel_t level, cpuwhich_t which, id_t id, size_t setsize, domainset_t *mask, int *policy);
int
cpuset_setdomain(cpulevel_t level, cpuwhich_t which, id_t id, size_t setsize, const domainset_t *mask, int policy);</code></pre><h2>DESCRIPTION</h2>
<p><code>cpuset_getdomain</code>() and <code>cpuset_setdomain</code>() allow the manipulation of sets of memory domains and allocation policy available to processes, threads, jails and other resources. These functions may manipulate sets of memory domains that contain many processes or per-object anonymous masks that affect only a single object.</p>
<p>The valid values for the <var>level</var> and <var>which</var> arguments are documented in cpuset(2). These arguments specify which object and which set of the object we are referring to. Not all possible combinations are valid. For example, only processes may belong to a numbered set accessed by a <var>level</var> argument of <code>CPU_LEVEL_CPUSET</code>. All resources, however, have a mask which may be manipulated with <code>CPU_LEVEL_WHICH</code>.</p>
<p>Masks of type <var>domainset_t</var> are composed using the <code>DOMAINSET</code> macros. The kernel tolerates large sets as long as all domains specified in the set exist. Sets smaller than the kernel uses generate an error on calls to <code>cpuset_getdomain</code>() even if the result set would fit within the user supplied set. Calls to <code>cpuset_setdomain</code>() tolerate small sets with no restrictions.</p>
<p>The supplied mask should have a size of <var>setsize</var> bytes. This size is usually provided by calling <code>sizeof(mask)</code> which is ultimately determined by the value of <code>DOMAINSET_SETSIZE</code> as defined in <code>&lt;sys/domainset.h&gt;</code>.</p>
<p><code>cpuset_getdomain</code>() retrieves the mask and policy from the object specified by <var>level</var>, <var>which</var> and <var>id</var> and stores it in the space provided by <var>mask</var> and <var>policy</var>.</p>
<p><code>cpuset_setdomain</code>() attempts to set the mask and policy for the object specified by <var>level</var>, <var>which</var> and <var>id</var> to the values in <var>mask</var> and <var>policy</var>.</p> <h2>ALLOCATION POLICIES</h2>
<p>Valid policy values are as follows:</p>
<dl> 
<dt><code>DOMAINSET_POLICY_ROUNDROBIN</code></dt> 
<dd>Memory is allocated on a round-robin basis by cycling through each domain in <var>mask</var>.</dd> 
<dt><code>DOMAINSET_POLICY_FIRSTTOUCH</code></dt> 
<dd>Memory is allocated on the domain local to the CPU the requesting thread is running on. Failure to allocate from this domain will fallback to round-robin.</dd> 
<dt><code>DOMAINSET_POLICY_PREFER</code></dt> 
<dd>Memory is allocated preferentially from the single domain specified in the mask. If memory is unavailable the domains listed in the parent cpuset will be visited in a round-robin order.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following error codes may be set in <var>errno</var>:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>level</var> or <var>which</var> argument was not a valid value.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>mask or</var> <var>policy</var> argument specified when calling <code>cpuset_setdomain</code>() was not a valid value.</dd> 
<dt>[<code>EDEADLK</code>]</dt> 
<dd>The <code>cpuset_setdomain</code>() call would leave a thread without a valid CPU to run on because the set does not overlap with the thread's anonymous mask.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The mask pointer passed was invalid.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The object specified by the <var>id</var> and <var>which</var> arguments could not be found.</dd> 
<dt>[<code>ERANGE</code>]</dt> 
<dd>The <var>domainsetsize</var> was either preposterously large or smaller than the kernel set size.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The calling process did not have the credentials required to complete the operation.</dd> 
<dt>[<code>ECAPMODE</code>]</dt> 
<dd>The calling process attempted to act on a process other than itself, while in capability mode. See capsicum(4).</dd>
</dl> <h2>SEE ALSO</h2>
<p>capsicum(4), cpuset(1), cpuset(2), cpuset_getid(2), cpuset_setid(2), cpuset_getaffinity(2), cpuset_setaffinity(2), cpuset(9)</p> <h2>HISTORY</h2>
<p>The <code>cpuset_getdomain</code> family of system calls first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>Jeffrey Roberson &lt;<a href="mailto:jeff@FreeBSD.org">jeff@FreeBSD.org</a>&gt;</p>
