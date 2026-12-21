---
title: "pthread_attr_getscope(3)"
name: "pthread_attr_getscope"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_getscope/"
description: "pthread_attr_setscope, pthread_attr_getscope – set/get contention scope attribute in thread attributes object"
---

<p>pthread_attr_setscope, pthread_attr_getscope – set/get contention scope attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setscope(pthread_attr_t *attr, int scope);
int pthread_attr_getscope(const pthread_attr_t *restrict attr,
                          int *restrict scope);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setscope</b>() function sets the contention scope attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>scope</i>. The contention scope attribute defines the set of threads against which a thread competes for resources such as the CPU. POSIX.1 specifies two possible values for <i>scope</i>:</p>
<dl> 
<dt><b>PTHREAD_SCOPE_SYSTEM</b></dt> 
<dd>The thread competes for resources with all other threads in all processes on the system that are in the same scheduling allocation domain (a group of one or more processors). <b>PTHREAD_SCOPE_SYSTEM</b> threads are scheduled relative to one another according to their scheduling policy and priority.</dd> 
<dt><b>PTHREAD_SCOPE_PROCESS</b></dt> 
<dd>The thread competes for resources with all other threads in the same process that were also created with the <b>PTHREAD_SCOPE_PROCESS</b> contention scope. <b>PTHREAD_SCOPE_PROCESS</b> threads are scheduled relative to other threads in the process according to their scheduling policy and priority. POSIX.1 leaves it unspecified how these threads contend with other threads in other process on the system or with other threads in the same process that were created with the <b>PTHREAD_SCOPE_SYSTEM</b> contention scope.</dd>
</dl>
<p>POSIX.1 requires that an implementation support at least one of these contention scopes. Linux supports <b>PTHREAD_SCOPE_SYSTEM</b>, but not <b>PTHREAD_SCOPE_PROCESS</b>.</p>
<p>On systems that support multiple contention scopes, then, in order for the parameter setting made by <b>pthread_attr_setscope</b>() to have effect when calling <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), the caller must use <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3) to set the inherit-scheduler attribute of the attributes object <i>attr</i> to <b>PTHREAD_EXPLICIT_SCHED</b>.</p>
<p>The <b>pthread_attr_getscope</b>() function returns the contention scope attribute of the thread attributes object referred to by <i>attr</i> in the buffer pointed to by <i>scope</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setscope</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid value was specified in <i>scope</i>.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd><i>scope</i> specified the value <b>PTHREAD_SCOPE_PROCESS</b>, which is not supported on Linux.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setscope (), pthread_attr_getscope ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The <b>PTHREAD_SCOPE_SYSTEM</b> contention scope typically indicates that a user-space thread is bound directly to a single kernel-scheduling entity. This is the case on Linux for the obsolete LinuxThreads implementation and the modern NPTL implementation, which are both 1:1 threading implementations.</p>
<p>POSIX.1 specifies that the default contention scope is implementation-defined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setaffinity_np/">pthread_attr_setaffinity_np</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedparam/">pthread_attr_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedpolicy/">pthread_attr_setschedpolicy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
