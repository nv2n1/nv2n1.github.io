---
title: "pthread_mutexattr_setpshared(3)"
name: "pthread_mutexattr_setpshared"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_setpshared/"
description: "pthread_mutexattr_getpshared, pthread_mutexattr_setpshared – get/set process-shared mutex attribute"
---

<p>pthread_mutexattr_getpshared, pthread_mutexattr_setpshared – get/set process-shared mutex attribute</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_getpshared(
                      const pthread_mutexattr_t *restrict attr,
                      int *restrict pshared);
int pthread_mutexattr_setpshared(pthread_mutexattr_t *attr,
                      int pshared);</code></pre><h2>DESCRIPTION</h2>
<p>These functions get and set the process-shared attribute in a mutex attributes object. This attribute must be appropriately set to ensure correct, efficient operation of a mutex created using this attributes object.</p>
<p>The process-shared attribute can have one of the following values:</p>
<dl> 
<dt><b>PTHREAD_PROCESS_PRIVATE</b></dt> 
<dd>Mutexes created with this attributes object are to be shared only among threads in the same process that initialized the mutex. This is the default value for the process-shared mutex attribute.</dd> 
<dt><b>PTHREAD_PROCESS_SHARED</b></dt> 
<dd>Mutexes created with this attributes object can be shared between any threads that have access to the memory containing the object, including threads in different processes.</dd>
</dl>
<p><b>pthread_mutexattr_getpshared</b>() places the value of the process-shared attribute of the mutex attributes object referred to by <i>attr</i> in the location pointed to by <i>pshared</i>.</p>
<p><b>pthread_mutexattr_setpshared</b>() sets the value of the process-shared attribute of the mutex attributes object referred to by <i>attr</i> to the value specified in <b>pshared</b>.</p>
<p>If <i>attr</i> does not refer to an initialized mutex attributes object, the behavior is undefined.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On error, they return a positive error number.</p> <h2>ERRORS</h2>
<p><b>pthread_mutexattr_setpshared</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>pshared</i> is invalid.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd><i>pshared</i> is <b>PTHREAD_PROCESS_SHARED</b> but the implementation does not support process-shared mutexes.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b>pthread_mutexattr_init</b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
