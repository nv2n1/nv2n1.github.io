---
title: "_umtx_op(2)"
name: "_umtx_op"
section: "2"
letter: "_"
url: "/docs/linux/man/2-_umtx_op/"
description: "_umtx_op – interface for implementation of userspace threading synchronization primitives"
---

<p><code>_umtx_op</code> – interface for implementation of userspace threading synchronization primitives</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/umtx.h&gt;
int
_umtx_op(void *obj, int op, u_long val, void *uaddr, void *uaddr2);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>_umtx_op</code>() system call provides kernel support for userspace implementation of the threading synchronization primitives. The 1:1 Threading Library (libthr, -lthr) uses the syscall to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread locks, like mutexes, condition variables and so on.</p> <h3>STRUCTURES</h3>
<p>The operations, performed by the <code>_umtx_op</code>() syscall, operate on userspace objects which are described by the following structures. Reserved fields and paddings are omitted. All objects require ABI-mandated alignment, but this is not currently enforced consistently on all architectures.</p>
<p>The following flags are defined for flag fields of all structures:</p>
<dl> 
<dt><code>USYNC_PROCESS_SHARED</code></dt> 
<dd>Allow selection of the process-shared sleep queue for the thread sleep container, when the lock ownership cannot be granted immediately, and the operation must sleep. The process-shared or process-private sleep queue is selected based on the attributes of the memory mapping which contains the first byte of the structure, see <a href="/docs/linux/man/2-mmap/">mmap</a>(2). Otherwise, if the flag is not specified, the process-private sleep queue is selected regardless of the memory mapping attributes, as an optimization. <p>See the SLEEP QUEUES subsection below for more details on sleep queues.</p> </dd>
</dl>
<dl> 
<dt><b>Mutex</b></dt> 
<dd> <pre>struct umutex {
	volatile lwpid_t m_owner;
	uint32_t         m_flags;
	uint32_t         m_ceilings[2];
	uintptr_t        m_rb_lnk;
};</pre> <p>The <code>m_owner</code> field is the actual lock. It contains either the thread identifier of the lock owner in the locked state, or zero when the lock is unowned. The highest bit set indicates that there is contention on the lock. The constants are defined for special values:</p> <dl> 
<dt><code>UMUTEX_UNOWNED</code></dt> 
<dd>Zero, the value stored in the unowned lock.</dd> 
<dt><code>UMUTEX_CONTESTED</code></dt> 
<dd>The contention indicator.</dd> 
<dt><code>UMUTEX_RB_OWNERDEAD</code></dt> 
<dd>A thread owning the robust mutex terminated. The mutex is in unlocked state.</dd> 
<dt><code>UMUTEX_RB_NOTRECOV</code></dt> 
<dd>The robust mutex is in a non-recoverable state. It cannot be locked until reinitialized.</dd> </dl> <p>The <code>m_flags</code> field may contain the following umutex-specific flags, in addition to the common flags:</p> <dl> 
<dt><code>UMUTEX_PRIO_INHERIT</code></dt> 
<dd>Mutex implements <i>Priority Inheritance</i> protocol.</dd> 
<dt><code>UMUTEX_PRIO_PROTECT</code></dt> 
<dd>Mutex implements <i>Priority Protection</i> protocol.</dd> 
<dt><code>UMUTEX_ROBUST</code></dt> 
<dd>Mutex is robust, as described in the ROBUST UMUTEXES section below.</dd> 
<dt><code>UMUTEX_NONCONSISTENT</code></dt> 
<dd>Robust mutex is in a transient non-consistent state. Not used by kernel.</dd> </dl> <p>In the manual page, mutexes not having <code>UMUTEX_PRIO_INHERIT</code> and <code>UMUTEX_PRIO_PROTECT</code> flags set, are called normal mutexes. Each type of mutex (normal, priority-inherited, and priority-protected) has a separate sleep queue associated with the given key.</p> <p>For priority protected mutexes, the <code>m_ceilings</code> array contains priority ceiling values. The <code>m_ceilings[0]</code> is the ceiling value for the mutex, as specified by IEEE Std 1003.1-2008 (“POSIX.1”) for the <i>Priority Protected</i> mutex protocol. The <code>m_ceilings[1]</code> is used only for the unlock of a priority protected mutex, when unlock is done in an order other than the reversed lock order. In this case, <code>m_ceilings[1]</code> must contain the ceiling value for the last locked priority protected mutex, for proper priority reassignment. If, instead, the unlocking mutex was the last priority propagated mutex locked by the thread, <code>m_ceilings[1]</code> should contain -1. This is required because kernel does not maintain the ordered lock list.</p> </dd> 
<dt><b>Condition variable</b></dt> 
<dd> <pre>struct ucond {
	volatile uint32_t c_has_waiters;
	uint32_t          c_flags;
	uint32_t          c_clockid;
};</pre> <p>A non-zero <code>c_has_waiters</code> value indicates that there are in-kernel waiters for the condition, executing the <code>UMTX_OP_CV_WAIT</code> request.</p> <p>The <code>c_flags</code> field contains flags. Only the common flags (<code>USYNC_PROCESS_SHARED</code>) are defined for ucond.</p> <p>The <code>c_clockid</code> member provides the clock identifier to use for timeout, when the <code>UMTX_OP_CV_WAIT</code> request has both the <code>CVWAIT_CLOCKID</code> flag and the timeout specified. Valid clock identifiers are a subset of those for <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2):</p> <ul> <li><code>CLOCK_MONOTONIC</code></li> <li><code>CLOCK_MONOTONIC_FAST</code></li> <li><code>CLOCK_MONOTONIC_PRECISE</code></li> <li><code>CLOCK_PROF</code></li> <li><code>CLOCK_REALTIME</code></li> <li><code>CLOCK_REALTIME_FAST</code></li> <li><code>CLOCK_REALTIME_PRECISE</code></li> <li><code>CLOCK_SECOND</code></li> <li><code>CLOCK_UPTIME</code></li> <li><code>CLOCK_UPTIME_FAST</code></li> <li><code>CLOCK_UPTIME_PRECISE</code></li> <li><code>CLOCK_VIRTUAL</code></li> </ul> </dd> 
<dt><b>Reader/writer lock</b></dt> 
<dd> <pre>struct urwlock {
	volatile int32_t rw_state;
	uint32_t         rw_flags;
	uint32_t         rw_blocked_readers;
	uint32_t         rw_blocked_writers;
};</pre> <p>The <code>rw_state</code> field is the actual lock. It contains both the flags and counter of the read locks which were granted. Names of the <code>rw_state</code> bits are following:</p> <dl> 
<dt><code>URWLOCK_WRITE_OWNER</code></dt> 
<dd>Write lock was granted.</dd> 
<dt><code>URWLOCK_WRITE_WAITERS</code></dt> 
<dd>There are write lock waiters.</dd> 
<dt><code>URWLOCK_READ_WAITERS</code></dt> 
<dd>There are read lock waiters.</dd> 
<dt><code>URWLOCK_READER_COUNT(c)</code></dt> 
<dd>Returns the count of currently granted read locks.</dd> </dl> <p>At any given time there may be only one thread to which the writer lock is granted on the <var>struct rwlock</var>, and no threads are granted read lock. Or, at the given time, up to <code>URWLOCK_MAX_READERS</code> threads may be granted the read lock simultaneously, but write lock is not granted to any thread.</p> <p>The following flags for the <code>rw_flags</code> member of <var>struct urwlock</var> are defined, in addition to the common flags:</p> <dl> 
<dt><code>URWLOCK_PREFER_READER</code></dt> 
<dd>If specified, immediately grant read lock requests when <code>urwlock</code> is already read-locked, even in presence of unsatisfied write lock requests. By default, if there is a write lock waiter, further read requests are not granted, to prevent unfair write lock waiter starvation.</dd> </dl> <p>The <code>rw_blocked_readers</code> and <code>rw_blocked_writers</code> members contain the count of threads which are sleeping in kernel, waiting for the associated request type to be granted. The fields are used by kernel to update the <code>URWLOCK_READ_WAITERS</code> and <code>URWLOCK_WRITE_WAITERS</code> flags of the <code>rw_state</code> lock after requesting thread was woken up.</p> </dd> 
<dt><b>Semaphore</b></dt> 
<dd> <pre>struct _usem2 {
	volatile uint32_t _count;
	uint32_t          _flags;
};</pre> <p>The <code>_count</code> word represents a counting semaphore. A non-zero value indicates an unlocked (posted) semaphore, while zero represents the locked state. The maximal supported semaphore count is <code>USEM_MAX_COUNT</code>.</p> <p>The <code>_count</code> word, besides the counter of posts (unlocks), also contains the <code>USEM_HAS_WAITERS</code> bit, which indicates that locked semaphore has waiting threads.</p> <p>The <code>USEM_COUNT()</code> macro, applied to the <code>_count</code> word, returns the current semaphore counter, which is the number of posts issued on the semaphore.</p> <p>The following bits for the <code>_flags</code> member of <var>struct _usem2</var> are defined, in addition to the common flags:</p> <dl> 
<dt><code>USEM_NAMED</code></dt> 
<dd>Flag is ignored by kernel.</dd> </dl> </dd> 
<dt><b>Timeout parameter</b></dt> 
<dd> <pre>struct _umtx_time {
	struct timespec _timeout;
	uint32_t        _flags;
	uint32_t        _clockid;
};</pre> <p>Several <code>_umtx_op</code>() operations allow the blocking time to be limited, failing the request if it cannot be satisfied in the specified time period. The timeout is specified by passing either the address of <var>struct timespec</var>, or its extended variant, <var>struct _umtx_time</var>, as the <var>uaddr2</var> argument of <code>_umtx_op</code>(). They are distinguished by the <var>uaddr</var> value, which must be equal to the size of the structure pointed to by <var>uaddr2</var>, casted to <var>uintptr_t</var>.</p> <p>The <code>_timeout</code> member specifies the time when the timeout should occur. Legal values for clock identifier <code>_clockid</code> are shared with the <var>clock_id</var> argument to the <a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2) function, and use the same underlying clocks. The specified clock is used to obtain the current time value. Interval counting is always performed by the monotonic wall clock.</p> <p>The <code>_flags</code> argument allows the following flags to further define the timeout behaviour:</p> <dl> 
<dt><code>UMTX_ABSTIME</code></dt> 
<dd>The <code>_timeout</code> value is the absolute time. The thread will be unblocked and the request failed when specified clock value is equal or exceeds the <code>_timeout.</code> <p>If the flag is absent, the timeout value is relative, that is the amount of time, measured by the monotonic wall clock from the moment of the request start.</p> </dd> </dl> </dd>
</dl> <h3>SLEEP QUEUES</h3>
<p>When a locking request cannot be immediately satisfied, the thread is typically put to <i>sleep</i>, which is a non-runnable state terminated by the <i>wake</i> operation. Lock operations include a <i>try</i> variant which returns an error rather than sleeping if the lock cannot be obtained. Also, <code>_umtx_op</code>() provides requests which explicitly put the thread to sleep.</p>
<p>Wakes need to know which threads to make runnable, so sleeping threads are grouped into containers called <i>sleep queues</i>. A sleep queue is identified by a key, which for <code>_umtx_op</code>() is defined as the physical address of some variable. Note that the <i>physical</i> address is used, which means that same variable mapped multiple times will give one key value. This mechanism enables the construction of <i>process-shared</i> locks.</p>
<p>A related attribute of the key is shareability. Some requests always interpret keys as private for the current process, creating sleep queues with the scope of the current process even if the memory is shared. Others either select the shareability automatically from the mapping attributes, or take additional input as the <code>USYNC_PROCESS_SHARED</code> common flag. This is done as optimization, allowing the lock scope to be limited regardless of the kind of backing memory.</p>
<p>Only the address of the start byte of the variable specified as key is important for determining corresponding sleep queue. The size of the variable does not matter, so, for example, sleep on the same address interpeted as <var>uint32_t</var> and <var>long</var> on a little-endian 64-bit platform would collide.</p>
<p>The last attribute of the key is the object type. The sleep queue to which a sleeping thread is assigned is an individual one for simple wait requests, mutexes, rwlocks, condvars and other primitives, even when the physical address of the key is same.</p>
<p>When waking up a limited number of threads from a given sleep queue, the highest priority threads that have been blocked for the longest on the queue are selected.</p> <h3>ROBUST UMUTEXES</h3>
<p>The <i>robust umutexes</i> are provided as a substrate for a userspace library to implement POSIX robust mutexes. A robust umutex must have the <code>UMUTEX_ROBUST</code> flag set.</p>
<p>On thread termination, the kernel walks two lists of mutexes. The two lists head addresses must be provided by a prior call to <code>UMTX_OP_ROBUST_LISTS</code> request. The lists are singly-linked. The link to next element is provided by the <code>m_rb_lnk</code> member of the <var>struct umutex</var>.</p>
<p>Robust list processing is aborted if the kernel finds a mutex with any of the following conditions:</p>
<ul> <li>the <code>UMUTEX_ROBUST</code> flag is not set</li> <li>not owned by the current thread, except when the mutex is pointed to by the <code>robust_inactive</code> member of the <var>struct umtx_robust_lists_params</var>, registered for the current thread</li> <li>the combination of mutex flags is invalid</li> <li>read of the umutex memory faults</li> <li>the list length limit described in libthr(3) is reached.</li>
</ul>
<p>Every mutex in both lists is unlocked as if the <code>UMTX_OP_MUTEX_UNLOCK</code> request is performed on it, but instead of the <code>UMUTEX_UNOWNED</code> value, the <code>m_owner</code> field is written with the <code>UMUTEX_RB_OWNERDEAD</code> value. When a mutex in the <code>UMUTEX_RB_OWNERDEAD</code> state is locked by kernel due to the <code>UMTX_OP_MUTEX_TRYLOCK</code> and <code>UMTX_OP_MUTEX_LOCK</code> requests, the lock is granted and <code>EOWNERDEAD</code> error is returned.</p>
<p>Also, the kernel handles the <code>UMUTEX_RB_NOTRECOV</code> value of <code>the m_owner</code> field specially, always returning the <code>ENOTRECOVERABLE</code> error for lock attempts, without granting the lock.</p> <h3>OPERATIONS</h3>
<p>The following operations, requested by the <var>op</var> argument to the function, are implemented:</p>
<dl> 
<dt><code>UMTX_OP_WAIT</code></dt> 
<dd>Wait. The arguments for the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to a variable of type <var>long</var>.</dd> 
<dt><var>val</var></dt> 
<dd>Current value of the <code>*obj</code>.</dd> </dl> <p>The current value of the variable pointed to by the <var>obj</var> argument is compared with the <var>val</var>. If they are equal, the requesting thread is put to interruptible sleep until woken up or the optionally specified timeout expires.</p> <p>The comparison and sleep are atomic. In other words, if another thread writes a new value to <code>*obj</code> and then issues <code>UMTX_OP_WAKE</code>, the request is guaranteed to not miss the wakeup, which might otherwise happen between comparison and blocking.</p> <p>The physical address of memory where the <var>*obj</var> variable is located, is used as a key to index sleeping threads.</p> <p>The read of the current value of the <code>*obj</code> variable is not guarded by barriers. In particular, it is the user's duty to ensure the lock acquire and release memory semantics, if the <code>UMTX_OP_WAIT</code> and <code>UMTX_OP_WAKE</code> requests are used as a substrate for implementing a simple lock.</p> <p>The request is not restartable. An unblocked signal delivered during the wait always results in sleep interruption and <code>EINTR</code> error.</p> <p>Optionally, a timeout for the request may be specified.</p> </dd> 
<dt><code>UMTX_OP_WAKE</code></dt> 
<dd>Wake the threads possibly sleeping due to <code>UMTX_OP_WAIT</code>. The arguments for the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to a variable, used as a key to find sleeping threads.</dd> 
<dt><var>val</var></dt> 
<dd>Up to <var>val</var> threads are woken up by this request. Specify <code>INT_MAX</code> to wake up all waiters.</dd> </dl> </dd> 
<dt><code>UMTX_OP_MUTEX_TRYLOCK</code></dt> 
<dd>Try to lock umutex. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the umutex.</dd> </dl> <p>Operates same as the <code>UMTX_OP_MUTEX_LOCK</code> request, but returns <code>EBUSY</code> instead of sleeping if the lock cannot be obtained immediately.</p> </dd> 
<dt><code>UMTX_OP_MUTEX_LOCK</code></dt> 
<dd>Lock umutex. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the umutex.</dd> </dl> <p>Locking is performed by writing the current thread id into the <code>m_owner</code> word of the <var>struct umutex</var>. The write is atomic, preserves the <code>UMUTEX_CONTESTED</code> contention indicator, and provides the acquire barrier for lock entrance semantic.</p> <p>If the lock cannot be obtained immediately because another thread owns the lock, the current thread is put to sleep, with <code>UMUTEX_CONTESTED</code> bit set before. Upon wake up, the lock conditions are re-tested.</p> <p>The request adheres to the priority protection or inheritance protocol of the mutex, specified by the <code>UMUTEX_PRIO_PROTECT</code> or <code>UMUTEX_PRIO_INHERIT</code> flag, respectively.</p> <p>Optionally, a timeout for the request may be specified.</p> <p>A request with a timeout specified is not restartable. An unblocked signal delivered during the wait always results in sleep interruption and <code>EINTR</code> error. A request without timeout specified is always restarted after return from a signal handler.</p> </dd> 
<dt><code>UMTX_OP_MUTEX_UNLOCK</code></dt> 
<dd>Unlock umutex. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the umutex.</dd> </dl> <p>Unlocks the mutex, by writing <code>UMUTEX_UNOWNED</code> (zero) value into <code>m_owner</code> word of the <var>struct umutex</var>. The write is done with a release barrier, to provide lock leave semantic.</p> <p>If there are threads sleeping in the sleep queue associated with the umutex, one thread is woken up. If more than one thread sleeps in the sleep queue, the <code>UMUTEX_CONTESTED</code> bit is set together with the write of the <code>UMUTEX_UNOWNED</code> value into <code>m_owner</code>.</p> <p>The request adheres to the priority protection or inheritance protocol of the mutex, specified by the <code>UMUTEX_PRIO_PROTECT</code> or <code>UMUTEX_PRIO_INHERIT</code> flag, respectively. See description of the <code>m_ceilings</code> member of the <var>struct umutex</var> structure for additional details of the request operation on the priority protected protocol mutex.</p> </dd> 
<dt><code>UMTX_OP_SET_CEILING</code></dt> 
<dd>Set ceiling for the priority protected umutex. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the umutex.</dd> 
<dt><var>val</var></dt> 
<dd>New ceiling value.</dd> 
<dt><var>uaddr</var></dt> 
<dd>Address of a variable of type <var>uint32_t</var>. If not <code>NULL</code> and the update was successful, the previous ceiling value is written to the location pointed to by <var>uaddr</var>.</dd> </dl> <p>The request locks the umutex pointed to by the <var>obj</var> parameter, waiting for the lock if not immediately available. After the lock is obtained, the new ceiling value <var>val</var> is written to the <code>m_ceilings[0]</code> member of the <var>struct umutex,</var> after which the umutex is unlocked.</p> <p>The locking does not adhere to the priority protect protocol, to conform to the POSIX requirements for the <a href="/docs/linux/man/3-pthread_mutex_setprioceiling/">pthread_mutex_setprioceiling</a>(3) interface.</p> </dd> 
<dt><code>UMTX_OP_CV_WAIT</code></dt> 
<dd>Wait for a condition. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the <var>struct ucond</var>.</dd> 
<dt><var>val</var></dt> 
<dd>Request flags, see below.</dd> 
<dt><var>uaddr</var></dt> 
<dd>Pointer to the umutex.</dd> 
<dt><var>uaddr2</var></dt> 
<dd>Optional pointer to a <var>struct timespec</var> for timeout specification.</dd> </dl> <p>The request must be issued by the thread owning the mutex pointed to by the <var>uaddr</var> argument. The <code>c_hash_waiters</code> member of the <var>struct ucond</var>, pointed to by the <var>obj</var> argument, is set to an arbitrary non-zero value, after which the <var>uaddr</var> mutex is unlocked (following the appropriate protocol), and the current thread is put to sleep on the sleep queue keyed by the <var>obj</var> argument. The operations are performed atomically. It is guaranteed to not miss a wakeup from <code>UMTX_OP_CV_SIGNAL</code> or <code>UMTX_OP_CV_BROADCAST</code> sent between mutex unlock and putting the current thread on the sleep queue.</p> <p>Upon wakeup, if the timeout expired and no other threads are sleeping in the same sleep queue, the <code>c_hash_waiters</code> member is cleared. After wakeup, the <var>uaddr</var> umutex is not relocked.</p> <p>The following flags are defined:</p> <dl> 
<dt><code>CVWAIT_ABSTIME</code></dt> 
<dd>Timeout is absolute.</dd> 
<dt><code>CVWAIT_CLOCKID</code></dt> 
<dd>Clockid is provided.</dd> </dl> <p>Optionally, a timeout for the request may be specified. Unlike other requests, the timeout value is specified directly by a <var>struct timespec</var>, pointed to by the <var>uaddr2</var> argument. If the <code>CVWAIT_CLOCKID</code> flag is provided, the timeout uses the clock from the <code>c_clockid</code> member of the <var>struct ucond</var>, pointed to by <var>obj</var> argument. Otherwise, <code>CLOCK_REALTIME</code> is used, regardless of the clock identifier possibly specified in the <var>struct _umtx_time</var>. If the <code>CVWAIT_ABSTIME</code> flag is supplied, the timeout specifies absolute time value, otherwise it denotes a relative time interval.</p> <p>The request is not restartable. An unblocked signal delivered during the wait always results in sleep interruption and <code>EINTR</code> error.</p> </dd> 
<dt><code>UMTX_OP_CV_SIGNAL</code></dt> 
<dd>Wake up one condition waiter. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to <var>struct ucond</var>.</dd> </dl> <p>The request wakes up at most one thread sleeping on the sleep queue keyed by the <var>obj</var> argument. If the woken up thread was the last on the sleep queue, the <code>c_has_waiters</code> member of the <var>struct ucond</var> is cleared.</p> </dd> 
<dt><code>UMTX_OP_CV_BROADCAST</code></dt> 
<dd>Wake up all condition waiters. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to <var>struct ucond</var>.</dd> </dl> <p>The request wakes up all threads sleeping on the sleep queue keyed by the <var>obj</var> argument. The <code>c_has_waiters</code> member of the <var>struct ucond</var> is cleared.</p> </dd> 
<dt><code>UMTX_OP_WAIT_UINT</code></dt> 
<dd>Same as <code>UMTX_OP_WAIT</code>, but the type of the variable pointed to by <var>obj</var> is <var>u_int</var> (a 32-bit integer).</dd> 
<dt><code>UMTX_OP_RW_RDLOCK</code></dt> 
<dd>Read-lock a <var>struct rwlock</var> lock. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the lock (of type <var>struct rwlock</var>) to be read-locked.</dd> 
<dt><var>val</var></dt> 
<dd>Additional flags to augment locking behaviour. The valid flags in the <var>val</var> argument are: <dl> 
<dt><code>URWLOCK_PREFER_READER</code></dt> <dd style="width: auto;"> </dd> </dl> </dd> </dl> <p>The request obtains the read lock on the specified <var>struct rwlock</var> by incrementing the count of readers in the <code>rw_state</code> word of the structure. If the <code>URWLOCK_WRITE_OWNER</code> bit is set in the word <code>rw_state</code>, the lock was granted to a writer which has not yet relinquished its ownership. In this case the current thread is put to sleep until it makes sense to retry.</p> <p>If the <code>URWLOCK_PREFER_READER</code> flag is set either in the <code>rw_flags</code> word of the structure, or in the <var>val</var> argument of the request, the presence of the threads trying to obtain the write lock on the same structure does not prevent the current thread from trying to obtain the read lock. Otherwise, if the flag is not set, and the <code>URWLOCK_WRITE_WAITERS</code> flag is set in <code>rw_state</code>, the current thread does not attempt to obtain read-lock. Instead it sets the <code>URWLOCK_READ_WAITERS</code> in the <code>rw_state</code> word and puts itself to sleep on corresponding sleep queue. Upon wakeup, the locking conditions are re-evaluated.</p> <p>Optionally, a timeout for the request may be specified.</p> <p>The request is not restartable. An unblocked signal delivered during the wait always results in sleep interruption and <code>EINTR</code> error.</p> </dd> 
<dt><code>UMTX_OP_RW_WRLOCK</code></dt> 
<dd>Write-lock a <var>struct rwlock</var> lock. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the lock (of type <var>struct rwlock</var>) to be write-locked.</dd> </dl> <p>The request obtains a write lock on the specified <var>struct rwlock</var>, by setting the <code>URWLOCK_WRITE_OWNER</code> bit in the <code>rw_state</code> word of the structure. If there is already a write lock owner, as indicated by the <code>URWLOCK_WRITE_OWNER</code> bit being set, or there are read lock owners, as indicated by the read-lock counter, the current thread does not attempt to obtain the write-lock. Instead it sets the <code>URWLOCK_WRITE_WAITERS</code> in the <code>rw_state</code> word and puts itself to sleep on corresponding sleep queue. Upon wakeup, the locking conditions are re-evaluated.</p> <p>Optionally, a timeout for the request may be specified.</p> <p>The request is not restartable. An unblocked signal delivered during the wait always results in sleep interruption and <code>EINTR</code> error.</p> </dd> 
<dt><code>UMTX_OP_RW_UNLOCK</code></dt> 
<dd>Unlock rwlock. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the lock (of type <var>struct rwlock</var>) to be unlocked.</dd> </dl> <p>The unlock type (read or write) is determined by the current lock state. Note that the <var>struct rwlock</var> does not save information about the identity of the thread which acquired the lock.</p> <p>If there are pending writers after the unlock, and the <code>URWLOCK_PREFER_READER</code> flag is not set in the <code>rw_flags</code> member of the <var>*obj</var> structure, one writer is woken up, selected as described in the SLEEP QUEUES subsection. If the <code>URWLOCK_PREFER_READER</code> flag is set, a pending writer is woken up only if there is no pending readers.</p> <p>If there are no pending writers, or, in the case that the <code>URWLOCK_PREFER_READER</code> flag is set, then all pending readers are woken up by unlock.</p> </dd> 
<dt><code>UMTX_OP_WAIT_UINT_PRIVATE</code></dt> 
<dd>Same as <code>UMTX_OP_WAIT_UINT</code>, but unconditionally select the process-private sleep queue.</dd> 
<dt><code>UMTX_OP_WAKE_PRIVATE</code></dt> 
<dd>Same as <code>UMTX_OP_WAKE</code>, but unconditionally select the process-private sleep queue.</dd> 
<dt><code>UMTX_OP_MUTEX_WAIT</code></dt> 
<dd>Wait for mutex availability. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Address of the mutex.</dd> </dl> <p>Similarly to the <code>UMTX_OP_MUTEX_LOCK</code>, put the requesting thread to sleep if the mutex lock cannot be obtained immediately. The <code>UMUTEX_CONTESTED</code> bit is set in the <code>m_owner</code> word of the mutex to indicate that there is a waiter, before the thread is added to the sleep queue. Unlike the <code>UMTX_OP_MUTEX_LOCK</code> request, the lock is not obtained.</p> <p>The operation is not implemented for priority protected and priority inherited protocol mutexes.</p> <p>Optionally, a timeout for the request may be specified.</p> <p>A request with a timeout specified is not restartable. An unblocked signal delivered during the wait always results in sleep interruption and <code>EINTR</code> error. A request without a timeout automatically restarts if the signal disposition requested restart via the <code>SA_RESTART</code> flag in <var>struct sigaction</var> member <code>sa_flags</code>.</p> </dd> 
<dt><code>UMTX_OP_NWAKE_PRIVATE</code></dt> 
<dd>Wake up a batch of sleeping threads. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the array of pointers.</dd> 
<dt><var>val</var></dt> 
<dd>Number of elements in the array pointed to by <var>obj</var>.</dd> </dl> <p>For each element in the array pointed to by <var>obj</var>, wakes up all threads waiting on the <i>private</i> sleep queue with the key being the byte addressed by the array element.</p> </dd> 
<dt><code>UMTX_OP_MUTEX_WAKE</code></dt> 
<dd>Check if a normal umutex is unlocked and wake up a waiter. The arguments for the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the umutex.</dd> </dl> <p>If the <code>m_owner</code> word of the mutex pointed to by the <var>obj</var> argument indicates unowned mutex, which has its contention indicator bit <code>UMUTEX_CONTESTED</code> set, clear the bit and wake up one waiter in the sleep queue associated with the byte addressed by the <var>obj</var>, if any. Only normal mutexes are supported by the request. The sleep queue is always one for a normal mutex type.</p> <p>This request is deprecated in favor of <code>UMTX_OP_MUTEX_WAKE2</code> since mutexes using it cannot synchronize their own destruction. That is, the <code>m_owner</code> word has already been set to <code>UMUTEX_UNOWNED</code> when this request is made, so that another thread can lock, unlock and destroy the mutex (if no other thread uses the mutex afterwards). Clearing the <code>UMUTEX_CONTESTED</code> bit may then modify freed memory.</p> </dd> 
<dt><code>UMTX_OP_MUTEX_WAKE2</code></dt> 
<dd>Check if a umutex is unlocked and wake up a waiter. The arguments for the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the umutex.</dd> 
<dt><var>val</var></dt> 
<dd>The umutex flags.</dd> </dl> <p>The request does not read the <code>m_flags</code> member of the <var>struct umutex</var>; instead, the <var>val</var> argument supplies flag information, in particular, to determine the sleep queue where the waiters are found for wake up.</p> <p>If the mutex is unowned, one waiter is woken up.</p> <p>If the mutex memory cannot be accessed, all waiters are woken up.</p> <p>If there is more than one waiter on the sleep queue, or there is only one waiter but the mutex is owned by a thread, the <code>UMUTEX_CONTESTED</code> bit is set in the <code>m_owner</code> word of the <var>struct umutex</var>.</p> </dd> 
<dt><code>UMTX_OP_SEM2_WAIT</code></dt> 
<dd>Wait until semaphore is available. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the semaphore (of type <var>struct _usem2</var>).</dd> </dl> <p>Put the requesting thread onto a sleep queue if the semaphore counter is zero. If the thread is put to sleep, the <code>USEM_HAS_WAITERS</code> bit is set in the <code>_count</code> word to indicate waiters. The function returns either due to <code>_count</code> indicating the semaphore is available (non-zero count due to post), or due to a wakeup. The return does not guarantee that the semaphore is available, nor does it consume the semaphore lock on successful return.</p> <p>Optionally, a timeout for the request may be specified.</p> <p>A request with non-absolute timeout value is not restartable. An unblocked signal delivered during such wait results in sleep interruption and <code>EINTR</code> error.</p> </dd> 
<dt><code>UMTX_OP_SEM2_WAKE</code></dt> 
<dd>Wake up waiters on semaphore lock. The arguments to the request are: <dl> 
<dt><var>obj</var></dt> 
<dd>Pointer to the semaphore (of type <var>struct _usem2</var>).</dd> </dl> <p>The request wakes up one waiter for the semaphore lock. The function does not increment the semaphore lock count. If the <code>USEM_HAS_WAITERS</code> bit was set in the <code>_count</code> word, and the last sleeping thread was woken up, the bit is cleared.</p> </dd> 
<dt><code>UMTX_OP_SHM</code></dt> 
<dd>Manage anonymous POSIX shared memory objects (see shm_open(2)), which can be attached to a byte of physical memory, mapped into the process address space. The objects are used to implement process-shared locks in <code>libthr</code>. <p>The <var>val</var> argument specifies the sub-request of the <code>UMTX_OP_SHM</code> request:</p> <dl> 
<dt><code>UMTX_SHM_CREAT</code></dt> 
<dd>Creates the anonymous shared memory object, which can be looked up with the specified key <var>uaddr.</var> If the object associated with the <var>uaddr</var> key already exists, it is returned instead of creating a new object. The object's size is one page. On success, the file descriptor referencing the object is returned. The descriptor can be used for mapping the object using <a href="/docs/linux/man/2-mmap/">mmap</a>(2), or for other shared memory operations.</dd> 
<dt><code>UMTX_SHM_LOOKUP</code></dt> 
<dd>Same as <code>UMTX_SHM_CREATE</code> request, but if there is no shared memory object associated with the specified key <var>uaddr</var>, an error is returned, and no new object is created.</dd> 
<dt><code>UMTX_SHM_DESTROY</code></dt> 
<dd>De-associate the shared object with the specified key <var>uaddr.</var> The object is destroyed after the last open file descriptor is closed and the last mapping for it is destroyed.</dd> 
<dt><code>UMTX_SHM_ALIVE</code></dt> 
<dd>Checks whether there is a live shared object associated with the supplied key <var>uaddr</var>. Returns zero if there is, and an error otherwise. This request is an optimization of the <code>UMTX_SHM_LOOKUP</code> request. It is cheaper when only the liveness of the associated object is asked for, since no file descriptor is installed in the process fd table on success.</dd> </dl> <p>The <var>uaddr</var> argument specifies the virtual address, which backing physical memory byte identity is used as a key for the anonymous shared object creation or lookup.</p> </dd> 
<dt><code>UMTX_OP_ROBUST_LISTS</code></dt> 
<dd>Register the list heads for the current thread's robust mutex lists. The arguments to the request are: <dl> 
<dt><var>val</var></dt> 
<dd>Size of the structure passed in the <var>uaddr</var> argument.</dd> 
<dt><var>uaddr</var></dt> 
<dd>Pointer to the structure of type <var>struct umtx_robust_lists_params</var>.</dd> </dl> <p>The structure is defined as</p> <pre>struct umtx_robust_lists_params {
	uintptr_t	robust_list_offset;
	uintptr_t	robust_priv_list_offset;
	uintptr_t	robust_inact_offset;
};</pre> <p>The <code>robust_list_offset</code> member contains address of the first element in the list of locked robust shared mutexes. The <code>robust_priv_list_offset</code> member contains address of the first element in the list of locked robust private mutexes. The private and shared robust locked lists are split to allow fast termination of the shared list on fork, in the child.</p> <p>The <code>robust_inact_offset</code> contains a pointer to the mutex which might be locked in nearby future, or might have been just unlocked. It is typically set by the lock or unlock mutex implementation code around the whole operation, since lists can be only changed race-free when the thread owns the mutex. The kernel inspects the <code>robust_inact_offset</code> in addition to walking the shared and private lists. Also, the mutex pointed to by <code>robust_inact_offset</code> is handled more loosely at the thread termination time, than other mutexes on the list. That mutex is allowed to be not owned by the current thread, in which case list processing is continued. See ROBUST UMUTEXES subsection for details.</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p>If successful, all requests, except <code>UMTX_SHM_CREAT</code> and <code>UMTX_SHM_LOOKUP</code> sub-requests of the <code>UMTX_OP_SHM</code> request, will return zero. The <code>UMTX_SHM_CREAT</code> and <code>UMTX_SHM_LOOKUP</code> return a shared memory file descriptor on success. On error -1 is returned, and the <var>errno</var> variable is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>_umtx_op</code>() operations can fail with the following errors:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>One of the arguments point to invalid memory.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The clock identifier, specified for the <var>struct _umtx_time</var> timeout parameter, or in the <code>c_clockid</code> member of <var>struct ucond,</var> is invalid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The type of the mutex, encoded by the <code>m_flags</code> member of <var>struct umutex</var>, is invalid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>m_owner</code> member of the <var>struct umutex</var> has changed the lock owner thread identifier during unlock.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>timeout.tv_sec</code> or <code>timeout.tv_nsec</code> member of <var>struct _umtx_time</var> is less than zero, or <code>timeout.tv_nsec</code> is greater than 1000000000.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>op</var> argument specifies invalid operation.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>uaddr</var> argument for the <code>UMTX_OP_SHM</code> request specifies invalid operation.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <code>UMTX_OP_SET_CEILING</code> request specifies non priority protected mutex.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The new ceiling value for the <code>UMTX_OP_SET_CEILING</code> request, or one or more of the values read from the <code>m_ceilings</code> array during lock or unlock operations, is greater than <code>RTP_PRIO_MAX</code>.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>Unlock attempted on an object not owned by the current thread.</dd> 
<dt>[<code>EOWNERDEAD</code>]</dt> 
<dd>The lock was requested on an umutex where the <code>m_owner</code> field was set to the <code>UMUTEX_RB_OWNERDEAD</code> value, indicating terminated robust mutex. The lock was granted to the caller, so this error in fact indicates success with additional conditions.</dd> 
<dt>[<code>ENOTRECOVERABLE</code>]</dt> 
<dd>The lock was requested on an umutex which <code>m_owner</code> field is equal to the <code>UMUTEX_RB_NOTRECOV</code> value, indicating abandoned robust mutex after termination. The lock was not granted to the caller.</dd> 
<dt>[<code>ENOTTY</code>]</dt> 
<dd>The shared memory object, associated with the address passed to the <code>UMTX_SHM_ALIVE</code> sub-request of <code>UMTX_OP_SHM</code> request, was destroyed.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>For the <code>UMTX_SHM_LOOKUP</code>, <code>UMTX_SHM_DESTROY</code>, and <code>UMTX_SHM_ALIVE</code> sub-requests of the <code>UMTX_OP_SHM</code> request, there is no shared memory object associated with the provided key.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <code>UMTX_SHM_CREAT</code> sub-request of the <code>UMTX_OP_SHM</code> request cannot be satisfied, because allocation of the shared memory object would exceed the <code>RLIMIT_UMTXP</code> resource limit, see <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2).</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>The maximum number of readers (<code>URWLOCK_MAX_READERS</code>) were already granted ownership of the given <var>struct rwlock</var> for read.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A try mutex lock operation was not able to obtain the lock.</dd> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd>The request specified a timeout in the <var>uaddr</var> and <var>uaddr2</var> arguments, and timed out before obtaining the lock or being woken up.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A signal was delivered during wait, for a non-restartable operation. Operations with timeouts are typically non-restartable, but timeouts specified in absolute time may be restartable.</dd> 
<dt>[<code>ERESTART</code>]</dt> 
<dd>A signal was delivered during wait, for a restartable operation. Mutex lock requests without timeout specified are restartable. The error is not returned to userspace code since restart is handled by usual adjustment of the instruction counter.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a>(2), <a href="/docs/linux/man/2-mmap/">mmap</a>(2), <a href="/docs/linux/man/2-setrlimit/">setrlimit</a>(2), shm_open(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), thr_exit(2), thr_kill(2), thr_kill2(2), thr_new(2), thr_self(2), thr_set_name(2), <a href="/docs/linux/man/3-signal/">signal</a>(3)</p> <h2>STANDARDS</h2>
<p>The <code>_umtx_op</code>() system call is non-standard and is used by the 1:1 Threading Library (libthr, -lthr) to implement IEEE Std 1003.1-2001 (“POSIX.1”) pthread(3) functionality.</p> <h2>BUGS</h2>
<p>A window between a unlocking robust mutex and resetting the pointer in the <code>robust_inact_offset</code> member of the registered <var>struct umtx_robust_lists_params</var> allows another thread to destroy the mutex, thus making the kernel inspect freed or reused memory. The <code>libthr</code> implementation is only vulnerable to this race when operating on a shared mutex. A possible fix for the current implementation is to strengthen the checks for shared mutexes before terminating them, in particular, verifying that the mutex memory is mapped from a shared memory object allocated by the <code>UMTX_OP_SHM</code> request. This is not done because it is believed that the race is adequately covered by other consistency checks, while adding the check would prevent alternative implementations of <code>libpthread</code>.</p>
