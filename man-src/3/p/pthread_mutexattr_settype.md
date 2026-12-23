---
title: "pthread_mutexattr_settype(3)"
name: "pthread_mutexattr_settype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_settype/"
description: "pthread_mutexattr_init, pthread_mutexattr_destroy – initialize and destroy a mutex attributes object"
---

<p>pthread_mutexattr_init, pthread_mutexattr_destroy – initialize and destroy a mutex attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_init(pthread_mutexattr_t *attr);
int pthread_mutexattr_destroy(pthread_mutexattr_t *attr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_mutexattr_init</b>() function initializes the mutex attributes object pointed to by <i>attr</i> with default values for all attributes defined by the implementation.</p>
<p>The results of initializing an already initialized mutex attributes object are undefined.</p>
<p>The <b>pthread_mutexattr_destroy</b>() function destroys a mutex attribute object (making it uninitialized). Once a mutex attributes object has been destroyed, it can be reinitialized with <b>pthread_mutexattr_init</b>().</p>
<p>The results of destroying an uninitialized mutex attributes object are undefined.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On error, they return a positive error number.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Subsequent changes to a mutex attributes object do not affect mutex that have already been initialized using that object.</p> <h2>SEE ALSO</h2>
<p><b>pthread_mutex_init</b>(3), <b><a href="/docs/linux/man/3-pthread_mutexattr_getpshared/">pthread_mutexattr_getpshared</a></b>(3), <b><a href="/docs/linux/man/3-pthread_mutexattr_getrobust/">pthread_mutexattr_getrobust</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
