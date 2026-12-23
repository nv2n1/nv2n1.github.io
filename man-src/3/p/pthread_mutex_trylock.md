---
title: "pthread_mutex_trylock(3)"
name: "pthread_mutex_trylock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_mutex_trylock/"
description: "pthread_mutex_init, pthread_mutex_lock, pthread_mutex_trylock, pthread_mutex_unlock, pthread_mutex_destroy – operations on mutexes"
---

<p>pthread_mutex_init, pthread_mutex_lock, pthread_mutex_trylock, pthread_mutex_unlock, pthread_mutex_destroy – operations on mutexes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
pthread_mutex_t fastmutex = PTHREAD_MUTEX_INITIALIZER;
pthread_mutex_t recmutex = PTHREAD_RECURSIVE_MUTEX_INITIALIZER_NP;
pthread_mutex_t errchkmutex = PTHREAD_ERRORCHECK_MUTEX_INITIALIZER_NP;
int pthread_mutex_init(pthread_mutex_t *mutex,
                       const pthread_mutexattr_t *mutexattr);
int pthread_mutex_lock(pthread_mutex_t *mutex);
int pthread_mutex_trylock(pthread_mutex_t *mutex);
int pthread_mutex_unlock(pthread_mutex_t *mutex);
int pthread_mutex_destroy(pthread_mutex_t *mutex);</code></pre><h2>DESCRIPTION</h2>
<p>A mutex is a MUTual EXclusion device, and is useful for protecting shared data structures from concurrent modifications, and implementing critical sections and monitors.</p>
<p>A mutex has two possible states: unlocked (not owned by any thread), and locked (owned by one thread). A mutex can never be owned by two different threads simultaneously. A thread attempting to lock a mutex that is already locked by another thread is suspended until the owning thread unlocks the mutex first.</p>
<p><b>pthread_mutex_init</b>() initializes the mutex object pointed to by <i>mutex</i> according to the mutex attributes specified in <i>mutexattr</i>. If <i>mutexattr</i> is NULL, default attributes are used instead.</p>
<p>The LinuxThreads implementation supports only one mutex attributes, the <i>mutex kind</i>, which is either &quot;fast&quot;, &quot;recursive&quot;, or &quot;error checking&quot;. The kind of a mutex determines whether it can be locked again by a thread that already owns it. The default kind is &quot;fast&quot;. See <b>pthread_mutexattr_init</b>(3) for more information on mutex attributes.</p>
<p>Variables of type <i>pthread_mutex_t</i> can also be initialized statically, using the constants <b>PTHREAD_MUTEX_INITIALIZER</b> (for fast mutexes), <b>PTHREAD_RECURSIVE_MUTEX_INITIALIZER_NP</b> (for recursive mutexes), and <b>PTHREAD_ERRORCHECK_MUTEX_INITIALIZER_NP</b> (for error checking mutexes).</p>
<p><b>pthread_mutex_lock</b>() locks the given mutex. If the mutex is currently unlocked, it becomes locked and owned by the calling thread, and <b>pthread_mutex_lock</b>() returns immediately. If the mutex is already locked by another thread, <b>pthread_mutex_lock</b>() suspends the calling thread until the mutex is unlocked.</p>
<p>If the mutex is already locked by the calling thread, the behavior of <b>pthread_mutex_lock</b>() depends on the kind of the mutex. If the mutex is of the &quot;fast&quot; kind, the calling thread is suspended until the mutex is unlocked, thus effectively causing the calling thread to deadlock. If the mutex is of the &quot;error checking&quot; kind, <b>pthread_mutex_lock</b>() returns immediately with the error code <b>EDEADLK</b>. If the mutex is of the &quot;recursive&quot; kind, <b>pthread_mutex_lock</b>() succeeds and returns immediately, recording the number of times the calling thread has locked the mutex. An equal number of <b>pthread_mutex_unlock</b>() operations must be performed before the mutex returns to the unlocked state.</p>
<p><b>pthread_mutex_trylock</b>() behaves identically to <b>pthread_mutex_lock</b>(), except that it does not block the calling thread if the mutex is already locked by another thread (or by the calling thread in the case of a &quot;fast&quot; mutex). Instead, <b>pthread_mutex_trylock</b>() returns immediately with the error code <b>EBUSY</b>.</p>
<p><b>pthread_mutex_unlock</b>() unlocks the given mutex. The mutex is assumed to be locked and owned by the calling thread on entrance to <b>pthread_mutex_unlock</b>(). If the mutex is of the &quot;fast&quot; kind, <b>pthread_mutex_unlock</b>() always returns it to the unlocked state. If it is of the &quot;recursive&quot; kind, it decrements the locking count of the mutex (number of <b>pthread_mutex_lock</b>() operations performed on it by the calling thread), and only when this count reaches zero is the mutex actually unlocked.</p>
<p>On &quot;error checking&quot; and &quot;recursive&quot; mutexes, <b>pthread_mutex_unlock</b>() actually checks at run-time that the mutex is locked on entrance, and that it was locked by the same thread that is now calling <b>pthread_mutex_unlock</b>(). If these conditions are not met, an error code is returned and the mutex remains unchanged. &quot;Fast&quot; mutexes perform no such checks, thus allowing a locked mutex to be unlocked by a thread other than its owner. This is non-portable behavior and must not be relied upon.</p>
<p><b>pthread_mutex_destroy</b>() destroys a mutex object, freeing the resources it might hold. The mutex must be unlocked on entrance. In the LinuxThreads implementation, no resources are associated with mutex objects, thus <b>pthread_mutex_destroy</b>() actually does nothing except checking that the mutex is unlocked.</p> <h2>CANCELLATION</h2>
<p>None of the mutex functions is a cancelation point, not even <b>pthread_mutex_lock</b>(), in spite of the fact that it can suspend a thread for arbitrary durations. This way, the status of mutexes at cancelation points is predictable, allowing cancelation handlers to unlock precisely those mutexes that need to be unlocked before the thread stops executing. Consequently, threads using deferred cancelation should never hold a mutex for extended periods of time.</p> <h2>ASYNC-SIGNAL SAFETY</h2>
<p>The mutex functions are not async-signal safe. What this means is that they should not be called from a signal handler. In particular, calling <b>pthread_mutex_lock</b>() or <b>pthread_mutex_unlock</b>() from a signal handler may deadlock the calling thread.</p> <h2>RETURN VALUE</h2>
<p><b>pthread_mutex_init</b>() always returns 0. The other mutex functions return 0 on success and a non-zero error code on error.</p> <h2>ERRORS</h2>
<p>The <b>pthread_mutex_lock</b>() function returns the following error code on error:</p> <dl> 
<dt><b>EINVAL</b></dt> 
<dd>The mutex has not been properly initialized.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>The mutex is already locked by the calling thread (&quot;error checking&quot; mutexes only).</dd>
</dl> <p>The <b>pthread_mutex_trylock</b>() function returns the following error codes on error:</p> <dl> 
<dt><b>EBUSY</b></dt> 
<dd>The mutex could not be acquired because it was currently locked.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The mutex has not been properly initialized.</dd>
</dl> <p>The <b>pthread_mutex_unlock</b>() function returns the following error code on error:</p> <dl> 
<dt><b>EINVAL</b></dt> 
<dd>The mutex has not been properly initialized.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling thread does not own the mutex (&quot;error checking&quot; mutexes only).</dd>
</dl> <p>The <b>pthread_mutex_destroy</b>() function returns the following error code on error:</p> <dl> 
<dt><b>EBUSY</b></dt> 
<dd>The mutex is currently locked.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pthread_mutexattr_init</b>(3), <b>pthread_mutexattr_setkind_np</b>(3), <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3).</p> <h2>EXAMPLE</h2>
<p>A shared global variable <i>x</i> can be protected by a mutex as follows:</p>
 <pre>int x;
pthread_mutex_t mut = PTHREAD_MUTEX_INITIALIZER;
</pre> <pre></pre>
<p>All accesses and modifications to <i>x</i> should be bracketed by calls to <b>pthread_mutex_lock</b>() and <b>pthread_mutex_unlock</b>() as follows:</p>
 <pre>pthread_mutex_lock(&amp;mut);
/* operate on x */
pthread_mutex_unlock(&amp;mut);
</pre> <pre></pre>
