---

title: "globus_mutexattr_destroy(3)"
name: "globus_mutexattr_destroy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_mutexattr_destroy/"
description: "globus_mutex – Mutual Exclusion"
---

<p>globus_mutex – Mutual Exclusion</p>
<p> <br/> - Mutual Exclusion.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>union globus_mutex_t Mutex. union globus_mutexattr_t Mutex attribute. struct globus_rmutex_t Recursive Mutex.</p><h3>Typedefs</h3><pre><code>typedef int globus_rmutexattr_t
Recursive mutex attribute.</code></pre><h3>Functions</h3><p>int globus_mutex_init (globus_mutex_t *mutex, globus_mutexattr_t *attr) Initialize a mutex. int globus_mutex_destroy (globus_mutex_t *mutex) Destroy a mutex. int globus_mutex_lock (globus_mutex_t *mutex) Lock a mutex. int globus_mutex_unlock (globus_mutex_t *mutex) Unlock a mutex. int globus_mutex_trylock (globus_mutex_t *mutex) Lock a mutex if it is not locked. int globus_mutexattr_init (globus_mutexattr_t *attr) Initialize a mutex attribute. int globus_mutexattr_destroy (globus_mutexattr_t *attr) Destroy a mutex attribute.</p><h3>Recursive Mutex</h3><p>int globus_rmutex_init (globus_rmutex_t *rmutex, globus_rmutexattr_t *rattr) Initialize a recursive mutex. int globus_rmutex_lock (globus_rmutex_t *rmutex) Lock a recursive mutex. int globus_rmutex_unlock (globus_rmutex_t *rmutex) Unlock a recursive mutex. int globus_rmutex_destroy (globus_rmutex_t *rmutex) Destroy a recursive mutex.</p><h2>Detailed Description</h2>
<p>Mutual Exclusion.</p>
<p>The Globus runtime includes three portable, related mutual exclusion primitives that can be used in applications and libraries. These are</p>
<ul> <li><b>globus_mutex_t</b>: a non-recursive, non-shared lock</li> <li><b>globus_rmutex_t</b>: a recursive non-shared lock</li> <li>globus_rw_mutex_t: a reader-writer lock</li>
</ul> <h2>Function Documentation</h2> <h3>int globus_mutex_destroy (<b>globus_mutex_t</b> * mutex)</h3>
<p>Destroy a mutex. The <b>globus_mutex_destroy()</b> function destroys the mutex pointed to by its <i>mutex</i> parameter. After a mutex is destroyed it may no longer be used unless it is again initialized by <b>globus_mutex_init()</b>. Behavior is undefined if <b>globus_mutex_destroy()</b> is called with a pointer to a locked mutex.</p>

<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to destroy</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_mutex_destroy()</b> returns GLOBUS_SUCCESS. Otherwise, a non-zero implementation-specific error value is returned.</p> <h3>int globus_mutex_init (<b>globus_mutex_t</b> * mutex, <b>globus_mutexattr_t</b> * attr)</h3>
<p>Initialize a mutex. The <b>globus_mutex_init()</b> function creates a mutex variable that can be used for synchronization. Currently, the <i>attr</i> parameter is ignored.</p>

<p><b>Parameters</b></p>
<p><i>mutex</i> Pointer to the mutex to initialize.
<br/>
<i>attr</i> Ignored.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_mutex_init()</b> initializes the mutex and returns GLOBUS_SUCCESS. Otherwise, a non-0 value is returned.</p> <h3>int globus_mutex_lock (<b>globus_mutex_t</b> * mutex)</h3>
<p>Lock a mutex. The <b>globus_mutex_lock()</b> function locks the mutex pointed to by its <i>mutex</i> parameter.</p>

<p>Upon successful return, the thread calling <b>globus_mutex_lock()</b> has an exclusive lock on the resources protected by <i>mutex</i>. Other threads calling <b>globus_mutex_lock()</b> will wait until that thread later calls <b>globus_mutex_unlock()</b> or <b>globus_cond_wait()</b> with that mutex. Depending on the thread model, calling globus_mutex_lock on a mutex locked by the current thread will either return an error or result in deadlock.</p>

<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to lock.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_mutex_lock()</b> returns GLOBUS_SUCCESS. Otherwise, a non-zero implementation-specific error value is returned.</p> <h3>int globus_mutex_trylock (<b>globus_mutex_t</b> * mutex)</h3>
<p>Lock a mutex if it is not locked. The <b>globus_mutex_trylock()</b> function locks the mutex pointed to by its <i>mutex</i> parameter if no thread has already locked the mutex. If <i>mutex</i> is locked, then <b>globus_mutex_trylock()</b> returns EBUSY and does not block the current thread or lock the mutex. Upon successful return, the thread calling <b>globus_mutex_trylock()</b> has an exclusive lock on the resources protected by <i>mutex</i>. Other threads calling <b>globus_mutex_lock()</b> will wait until that thread later calls <b>globus_mutex_unlock()</b> or <b>globus_cond_wait()</b> with that mutex.</p>

<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to lock.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_mutex_trylock()</b> returns GLOBUS_SUCCESS and locks the mutex. If another thread holds the lock, <b>globus_mutex_trylock()</b> returns EBUSY. Otherwise, a non-zero implementation-specific error value is returned.</p> <h3>int globus_mutex_unlock (<b>globus_mutex_t</b> * mutex)</h3>
<p>Unlock a mutex. The <b>globus_mutex_unlock()</b> function unlocks the mutex pointed to by its <i>mutex</i> parameter. Upon successful return, the thread calling <b>globus_mutex_unlock()</b> no longer has an exclusive lock on the resources protected by <i>mutex</i>. Another thread calling <b>globus_mutex_lock()</b> may be unblocked so that it may acquire the mutex. Behavior is undefined if globus_mutex_unlock is called with an unlocked mutex.</p>

<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to unlock.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_mutex_unlock()</b> returns GLOBUS_SUCCESS. Otherwise, a non-zero implementation-specific error value is returned.</p> <h3>int globus_mutexattr_destroy (<b>globus_mutexattr_t</b> * attr)</h3>
<p>Destroy a mutex attribute. The <b>globus_mutexattr_destroy()</b> function destroys the mutex attribute structure pointed to by its <i>attr</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> Attribute structure to destroy.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_mutexattr_destroy()</b> returns GLOBUS_SUCCESS and modifies the attribute pointed to by <i>attr</i>. If an error occurs, <b>globus_mutexattr_destroy()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_mutexattr_init (<b>globus_mutexattr_t</b> * attr)</h3>
<p>Initialize a mutex attribute. The <b>globus_mutexattr_init()</b> function initializes the mutex attribute structure pointed to by its <i>attr</i> parameter. Currently there are no attribute values that can be set via this API, so there's no real use to calling this function.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> Attribute structure to initialize.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_mutexattr_init()</b> returns GLOBUS_SUCCESS and modifies the attribute pointed to by <i>attr</i>. If an error occurs, <b>globus_mutexattr_init()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_rmutex_destroy (<b>globus_rmutex_t</b> * rmutex)</h3>
<p>Destroy a recursive mutex. The <b>globus_rmutex_destroy()</b> function destroys a recursive mutex If the mutex is currently locked, behavior is undefined.</p>

<p><b>Parameters</b></p>
<p><i>rmutex</i> Mutex to unlock</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>int globus_rmutex_init (<b>globus_rmutex_t</b> * rmutex, <b>globus_rmutexattr_t</b> * rattr)</h3>
<p>Initialize a recursive mutex. The <b>globus_rmutex_init()</b> function initializes a recursive mutex, that is, one which may be locked multiple times by a single thread without causing deadlock.</p>
<p><b>Parameters</b></p>
<p><i>rmutex</i> A pointer to the mutex to initialize
<br/>
<i>rattr</i> IGNORED</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_rmutex_init()</b> initializes the mutex and returns GLOBUS_SUCCESS; otherwise, it returns a non-zero error code.</p> <h3>int globus_rmutex_lock (<b>globus_rmutex_t</b> * rmutex)</h3>
<p>Lock a recursive mutex. The <b>globus_rmutex_lock()</b> function acquires the lock controlled by <i>rmutex</i>. This may be called multiple times in a single thread without causing deadlock, provided that a call to <b>globus_rmutex_unlock()</b> is called the same number of times as <b>globus_rmutex_lock()</b>. Once acquired, all other threads calling this function will be blocked until the mutex is completely unlocked.</p>

<p><b>Parameters</b></p>
<p><i>rmutex</i> A pointer to the mutex to lock</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_rmutex_init()</b> increases the lock level for the mutex, blocks other threads trying to acquire the same mutex, and returns GLOBUS_SUCCESS; otherwise, it returns a non-zero error code.</p> <h3>int globus_rmutex_unlock (<b>globus_rmutex_t</b> * rmutex)</h3>
<p>Unlock a recursive mutex. The <b>globus_rmutex_unlock()</b> function decrements the lock count for the lock pointed to by <i>rmutex</i>. If the lock count is reduced to zero, it also unblocks a thread which is trying to acquire the lock if there is one.</p>

<p><b>Parameters</b></p>
<p><i>rmutex</i> Mutex to unlock</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
