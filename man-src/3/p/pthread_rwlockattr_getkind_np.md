---
title: "pthread_rwlockattr_getkind_np(3)"
name: "pthread_rwlockattr_getkind_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_rwlockattr_getkind_np/"
description: "pthread_rwlockattr_setkind_np, pthread_rwlockattr_getkind_np – set/get the read-write lock kind of the thread read-write lock attribute object"
---

<p>pthread_rwlockattr_setkind_np, pthread_rwlockattr_getkind_np – set/get the read-write lock kind of the thread read-write lock attribute object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_rwlockattr_setkind_np(pthread_rwlockattr_t *attr,
                       int pref);
int pthread_rwlockattr_getkind_np(
                       const pthread_rwlockattr_t *restrict attr,
                       int *restrict pref);
</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_rwlockattr_setkind_np(), pthread_rwlockattr_getkind_np():</p><pre><code>    _XOPEN_SOURCE &gt;= 500 || _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_rwlockattr_setkind_np</b>() function sets the &quot;lock kind&quot; attribute of the read-write lock attribute object referred to by <i>attr</i> to the value specified in <i>pref</i>. The argument <i>pref</i> may be set to one of the following:</p>
<dl> 
<dt><b>PTHREAD_RWLOCK_PREFER_READER_NP</b></dt> 
<dd>This is the default. A thread may hold multiple read locks; that is, read locks are recursive. According to The Single Unix Specification, the behavior is unspecified when a reader tries to place a lock, and there is no write lock but writers are waiting. Giving preference to the reader, as is set by <b>PTHREAD_RWLOCK_PREFER_READER_NP</b>, implies that the reader will receive the requested lock, even if a writer is waiting. As long as there are readers, the writer will be starved.</dd> 
<dt><b>PTHREAD_RWLOCK_PREFER_WRITER_NP</b></dt> 
<dd>This is intended as the write lock analog of <b>PTHREAD_RWLOCK_PREFER_READER_NP</b>. This is ignored by glibc because the POSIX requirement to support recursive read locks would cause this option to create trivial deadlocks; instead use <b>PTHREAD_RWLOCK_PREFER_WRITER_NONRECURSIVE_NP</b> which ensures the application developer will not take recursive read locks thus avoiding deadlocks.</dd> 
<dt><b>PTHREAD_RWLOCK_PREFER_WRITER_NONRECURSIVE_NP</b></dt> 
<dd>Setting the lock kind to this avoids writer starvation as long as any read locking is not done in a recursive fashion.</dd>
</dl>
<p>The <b>pthread_rwlockattr_getkind_np</b>() function returns the value of the lock kind attribute of the read-write lock attribute object referred to by <i>attr</i> in the pointer <i>pref</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. Given valid pointer arguments, <b>pthread_rwlockattr_getkind_np</b>() always succeeds. On error, <b>pthread_rwlockattr_setkind_np</b>() returns a nonzero error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>pref</i> specifies an unsupported value.</dd>
</dl> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the names.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
