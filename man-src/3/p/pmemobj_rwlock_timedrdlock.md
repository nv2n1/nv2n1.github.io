---
title: "pmemobj_rwlock_timedrdlock(3)"
name: "pmemobj_rwlock_timedrdlock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_rwlock_timedrdlock/"
description: "pmemobj_mutex_zero(), pmemobj_mutex_lock(), pmemobj_mutex_timedlock(), pmemobj_mutex_trylock(), pmemobj_mutex_unlock(),"
---

<p><b>pmemobj_mutex_zero</b>(), <b>pmemobj_mutex_lock</b>(), <b>pmemobj_mutex_timedlock</b>(), <b>pmemobj_mutex_trylock</b>(), <b>pmemobj_mutex_unlock</b>(),</p>
<p><b>pmemobj_rwlock_zero</b>(), <b>pmemobj_rwlock_rdlock</b>(), <b>pmemobj_rwlock_wrlock</b>(), <b>pmemobj_rwlock_timedrdlock</b>(), <b>pmemobj_rwlock_timedwrlock</b>(), <b>pmemobj_rwlock_tryrdlock</b>(), <b>pmemobj_rwlock_trywrlock</b>(), <b>pmemobj_rwlock_unlock</b>(),</p>
<p><b>pmemobj_cond_zero</b>(), <b>pmemobj_cond_broadcast</b>(), <b>pmemobj_cond_signal</b>(), <b>pmemobj_cond_timedwait</b>(), <b>pmemobj_cond_wait</b>() - pmemobj synchronization primitives</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
void pmemobj_mutex_zero(PMEMobjpool *pop, PMEMmutex *mutexp);
int pmemobj_mutex_lock(PMEMobjpool *pop, PMEMmutex *mutexp);
int pmemobj_mutex_timedlock(PMEMobjpool *pop, PMEMmutex *restrict mutexp,
    const struct timespec *restrict abs_timeout);
int pmemobj_mutex_trylock(PMEMobjpool *pop, PMEMmutex *mutexp);
int pmemobj_mutex_unlock(PMEMobjpool *pop, PMEMmutex *mutexp);
void pmemobj_rwlock_zero(PMEMobjpool *pop, PMEMrwlock *rwlockp);
int pmemobj_rwlock_rdlock(PMEMobjpool *pop, PMEMrwlock *rwlockp);
int pmemobj_rwlock_wrlock(PMEMobjpool *pop, PMEMrwlock *rwlockp);
int pmemobj_rwlock_timedrdlock(PMEMobjpool *pop, PMEMrwlock *restrict rwlockp,
    const struct timespec *restrict abs_timeout);
int pmemobj_rwlock_timedwrlock(PMEMobjpool *pop, PMEMrwlock *restrict rwlockp,
    const struct timespec *restrict abs_timeout);
int pmemobj_rwlock_tryrdlock(PMEMobjpool *pop, PMEMrwlock *rwlockp);
int pmemobj_rwlock_trywrlock(PMEMobjpool *pop, PMEMrwlock *rwlockp);
int pmemobj_rwlock_unlock(PMEMobjpool *pop, PMEMrwlock *rwlockp);
void pmemobj_cond_zero(PMEMobjpool *pop, PMEMcond *condp);
int pmemobj_cond_broadcast(PMEMobjpool *pop, PMEMcond *condp);
int pmemobj_cond_signal(PMEMobjpool *pop, PMEMcond *condp);
int pmemobj_cond_timedwait(PMEMobjpool *pop, PMEMcond *restrict condp,
    PMEMmutex *restrict mutexp, const struct timespec *restrict abs_timeout);
int pmemobj_cond_wait(PMEMobjpool *pop, PMEMcond *restrict condp,
    PMEMmutex *restrict mutexp);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libpmemobj</b>(7) provides several types of synchronization primitives designed to be used with persistent memory. The pmem-aware lock implementation is based on the standard POSIX Threads Library, as described in <b><a href="/docs/linux/man/3-pthread_mutex_init/">pthread_mutex_init</a></b>(3), <b>pthread_rwlock_init</b>(3) and <b><a href="/docs/linux/man/3-pthread_cond_init/">pthread_cond_init</a></b>(3). Pmem-aware locks provide semantics similar to standard <b>pthread</b> locks, except that they are embedded in pmem-resident objects and are considered initialized by zeroing them. Therefore, locks allocated with <b>pmemobj_zalloc</b>(3) or <b>pmemobj_tx_zalloc</b>(3) do not require another initialization step. For performance reasons, they are also padded up to 64 bytes (cache line size).</p>
<p>On FreeBSD, since all <b>pthread</b> locks are dynamically allocated, while the lock object is still padded up to 64 bytes for consistency with Linux, only the pointer to the lock is embedded in the pmem-resident object. <b>libpmemobj</b>(7) transparently manages freeing of the locks when the pool is closed.</p>
<p>The fundamental property of pmem-aware locks is their automatic reinitialization every time the persistent object store pool is opened. Thus, all the pmem-aware locks may be considered initialized (unlocked) immediately after the pool is opened, regardless of their state at the time the pool was closed for the last time.</p>
<p>Pmem-aware mutexes, read/write locks and condition variables must be declared with the <i>PMEMmutex</i>, <i>PMEMrwlock</i>, or <i>PMEMcond</i> type, respectively.</p>
<p>The <b>pmemobj_mutex_zero</b>() function explicitly initializes the pmem-aware mutex <i>mutexp</i> by zeroing it. Initialization is not necessary if the object containing the mutex has been allocated using <b>pmemobj_zalloc</b>(3) or <b>pmemobj_tx_zalloc</b>(3).</p>
<p>The <b>pmemobj_mutex_lock</b>() function locks the pmem-aware mutex <i>mutexp</i>. If the mutex is already locked, the calling thread will block until the mutex becomes available. If this is the first use of the mutex since the opening of the pool <i>pop</i>, the mutex is automatically reinitialized and then locked.</p>
<p><b>pmemobj_mutex_timedlock</b>() performs the same action as <b>pmemobj_mutex_lock</b>(), but will not wait beyond <i>abs_timeout</i> to obtain the lock before returning.</p>
<p>The <b>pmemobj_mutex_trylock</b>() function locks pmem-aware mutex <i>mutexp</i>. If the mutex is already locked, <b>pthread_mutex_trylock</b>() will not block waiting for the mutex, but will return an error. If this is the first use of the mutex since the opening of the pool <i>pop</i>, the mutex is automatically reinitialized and then locked.</p>
<p>The <b>pmemobj_mutex_unlock</b>() function unlocks the pmem-aware mutex <i>mutexp</i>. Undefined behavior follows if a thread tries to unlock a mutex that has not been locked by it, or if a thread tries to release a mutex that is already unlocked or has not been initialized.</p>
<p>The <b>pmemobj_rwlock_zero</b>() function is used to explicitly initialize the pmem-aware read/write lock <i>rwlockp</i> by zeroing it. Initialization is not necessary if the object containing the lock has been allocated using <b>pmemobj_zalloc</b>(3) or <b>pmemobj_tx_zalloc</b>(3).</p>
<p>The <b>pmemobj_rwlock_rdlock</b>() function acquires a read lock on <i>rwlockp</i>, provided that the lock is not presently held for writing and no writer threads are presently blocked on the lock. If the read lock cannot be acquired immediately, the calling thread blocks until it can acquire the lock. If this is the first use of the lock since the opening of the pool <i>pop</i>, the lock is automatically reinitialized and then acquired.</p>
<p><b>pmemobj_rwlock_timedrdlock</b>() performs the same action as <b>pmemobj_rwlock_rdlock</b>(), but will not wait beyond <i>abs_timeout</i> to obtain the lock before returning. A thread may hold multiple concurrent read locks. If so, <b>pmemobj_rwlock_unlock</b>() must be called once for each lock obtained. The results of acquiring a read lock while the calling thread holds a write lock are undefined.</p>
<p>The <b>pmemobj_rwlock_wrlock</b>() function blocks until a write lock can be acquired against read/write lock <i>rwlockp</i>. If this is the first use of the lock since the opening of the pool <i>pop</i>, the lock is automatically reinitialized and then acquired.</p>
<p><b>pmemobj_rwlock_timedwrlock</b>() performs the same action, but will not wait beyond <i>abs_timeout</i> to obtain the lock before returning.</p>
<p>The <b>pmemobj_rwlock_tryrdlock</b>() function performs the same action as <b>pmemobj_rwlock_rdlock</b>(), but does not block if the lock cannot be immediately obtained. The results are undefined if the calling thread already holds the lock at the time the call is made.</p>
<p>The <b>pmemobj_rwlock_trywrlock</b>() function performs the same action as <b>pmemobj_rwlock_wrlock</b>(), but does not block if the lock cannot be immediately obtained. The results are undefined if the calling thread already holds the lock at the time the call is made.</p>
<p>The <b>pmemobj_rwlock_unlock</b>() function is used to release the read/write lock previously obtained by <b>pmemobj_rwlock_rdlock</b>(), <b>pmemobj_rwlock_wrlock</b>(), <b>pthread_rwlock_tryrdlock</b>(), or <b>pmemobj_rwlock_trywrlock</b>().</p>
<p>The <b>pmemobj_cond_zero</b>() function explicitly initializes the pmem-aware condition variable <i>condp</i> by zeroing it. Initialization is not necessary if the object containing the condition variable has been allocated using <b>pmemobj_zalloc</b>(3) or <b>pmemobj_tx_zalloc</b>(3).</p>
<p>The difference between <b>pmemobj_cond_broadcast</b>() and <b>pmemobj_cond_signal</b>() is that the former unblocks all threads waiting for the condition variable, whereas the latter blocks only one waiting thread. If no threads are waiting on <i>condp</i>, neither function has any effect. If more than one thread is blocked on a condition variable, the used scheduling policy determines the order in which threads are unblocked. The same mutex used for waiting must be held while calling either function. Although neither function strictly enforces this requirement, undefined behavior may follow if the mutex is not held.</p>
<p>The <b>pmemobj_cond_timedwait</b>() and <b>pmemobj_cond_wait</b>() functions block on a condition variable. They must be called with mutex <i>mutexp</i> locked by the calling thread, or undefined behavior results. These functions atomically release mutex <i>mutexp</i> and cause the calling thread to block on the condition variable <i>condp</i>; atomically here means “atomically with respect to access by another thread to the mutex and then the condition variable”. That is, if another thread is able to acquire the mutex after the about-to-block thread has released it, then a subsequent call to <b>pmemobj_cond_broadcast</b>() or <b>pmemobj_cond_signal</b>() in that thread will behave as if it were issued after the about-to-block thread has blocked. Upon successful return, the mutex will be locked and owned by the calling thread.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmemobj_mutex_zero</b>(), <b>pmemobj_rwlock_zero</b>() and <b>pmemobj_cond_zero</b>() functions return no value.</p>
<p>Other locking functions return 0 on success. Otherwise, an error number will be returned to indicate the error.</p> <h2>SEE ALSO</h2>
<p><b>pmemobj_tx_zalloc</b>(3), <b>pmemobj_zalloc</b>(3), <b><a href="/docs/linux/man/3-pthread_cond_init/">pthread_cond_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_mutex_init/">pthread_mutex_init</a></b>(3), <b>pthread_rwlock_init</b>(3), <b>libpmem</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
