---
title: "pthread_mutexattr_setkind_np(3)"
name: "pthread_mutexattr_setkind_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutexattr_setkind_np/"
description: "pthread_mutexattr_setkind_np, pthread_mutexattr_getkind_np – deprecated mutex creation attributes"
---

<p>pthread_mutexattr_setkind_np, pthread_mutexattr_getkind_np – deprecated mutex creation attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_mutexattr_setkind_np(pthread_mutexattr_t *attr, int kind);
int pthread_mutexattr_getkind_np(const pthread_mutexattr_t *attr,
                                 int *kind);</code></pre><h2>DESCRIPTION</h2>
<p>These functions are deprecated, use <b>pthread_mutexattr_settype</b>(3) and <b>pthread_mutexattr_gettype</b>(3) instead.</p> <h2>RETURN VALUE</h2>
<p><b>pthread_mutexattr_getkind_np</b>() always returns 0.</p>
<p><b>pthread_mutexattr_setkind_np</b>() returns 0 on success and a non-zero error code on error.</p> <h2>ERRORS</h2>
<p>On error, <b>pthread_mutexattr_setkind_np</b>() returns the following error code:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>kind</i> is neither <b>PTHREAD_MUTEX_FAST_NP</b> nor <b>PTHREAD_MUTEX_RECURSIVE_NP</b> nor <b>PTHREAD_MUTEX_ERRORCHECK_NP</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pthread_mutexattr_settype</b>(3), <b>pthread_mutexattr_gettype</b>(3).</p>
