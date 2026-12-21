---
title: "pthread_spin_trylock(3)"
name: "pthread_spin_trylock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_spin_trylock/"
description: "pthread_spin_lock, pthread_spin_trylock, pthread_spin_unlock – lock and unlock a spin lock"
---

<p>pthread_spin_lock, pthread_spin_trylock, pthread_spin_unlock – lock and unlock a spin lock</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_spin_lock(pthread_spinlock_t *lock);
int pthread_spin_trylock(pthread_spinlock_t *lock);
int pthread_spin_unlock(pthread_spinlock_t *lock);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_spin_lock(), pthread_spin_trylock():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_spin_lock</b>() function locks the spin lock referred to by <i>lock</i>. If the spin lock is currently unlocked, the calling thread acquires the lock immediately. If the spin lock is currently locked by another thread, the calling thread spins, testing the lock until it becomes available, at which point the calling thread acquires the lock.</p>
<p>Calling <b>pthread_spin_lock</b>() on a lock that is already held by the caller or a lock that has not been initialized with <b><a href="/docs/linux/man/3-pthread_spin_init/">pthread_spin_init</a></b>(3) results in undefined behavior.</p>
<p>The <b>pthread_spin_trylock</b>() function is like <b>pthread_spin_lock</b>(), except that if the spin lock referred to by <i>lock</i> is currently locked, then, instead of spinning, the call returns immediately with the error <b>EBUSY</b>.</p>
<p>The <b>pthread_spin_unlock</b>() function unlocks the spin lock referred to <i>lock</i>. If any threads are spinning on the lock, one of those threads will then acquire the lock.</p>
<p>Calling <b>pthread_spin_unlock</b>() on a lock that is not held by the caller results in undefined behavior.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return zero. On failure, they return an error number.</p> <h2>ERRORS</h2>
<p><b>pthread_spin_lock</b>() may fail with the following errors:</p>
<dl> 
<dt><b>EDEADLOCK</b></dt> 
<dd>The system detected a deadlock condition.</dd>
</dl>
<p><b>pthread_spin_trylock</b>() fails with the following errors:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd>The spin lock is currently locked by another thread.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2. POSIX.1-2001.</p> <h2>CAVEATS</h2>
<p>Applying any of the functions described on this page to an uninitialized spin lock results in undefined behavior.</p>
<p>Carefully read NOTES in <b><a href="/docs/linux/man/3-pthread_spin_init/">pthread_spin_init</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_spin_destroy/">pthread_spin_destroy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_spin_init/">pthread_spin_init</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
