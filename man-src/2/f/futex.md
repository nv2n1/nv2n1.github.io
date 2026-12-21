---

title: "futex(2)"
name: "futex"
section: "2"
letter: "f"
url: "/docs/linux/man/2-futex/"
description: "futex – fast user-space locking"
---

<p>futex – fast user-space locking</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;  /* Definition of FUTEX_* constants */
#include &lt;sys/syscall.h&gt;  /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_futex, uint32_t *uaddr, int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>futex</b>() system call provides a method for waiting until a certain condition becomes true. It is typically used as a blocking construct in the context of shared-memory synchronization. When using futexes, the majority of the synchronization operations are performed in user space. A user-space program employs the <b>futex</b>() system call only when it is likely that the program has to block for a longer time until the condition becomes true. Other <b>futex</b>() operations can be used to wake any processes or threads waiting for a particular condition.</p>
<p>A futex is a 32-bit value—referred to below as a <i>futex word</i>—whose address is supplied to the <b>futex</b>() system call. (Futexes are 32 bits in size on all platforms, including 64-bit systems.) All futex operations are governed by this value. In order to share a futex between processes, the futex is placed in a region of shared memory, created using (for example) <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) or <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2). (Thus, the futex word may have different virtual addresses in different processes, but these addresses all refer to the same location in physical memory.) In a multithreaded program, it is sufficient to place the futex word in a global variable shared by all threads.</p>
<p>When executing a futex operation that requests to block a thread, the kernel will block only if the futex word has the value that the calling thread supplied (as one of the arguments of the <b>futex</b>() call) as the expected value of the futex word. The loading of the futex word's value, the comparison of that value with the expected value, and the actual blocking will happen atomically and will be totally ordered with respect to concurrent operations performed by other threads on the same futex word. Thus, the futex word is used to connect the synchronization in user space with the implementation of blocking by the kernel. Analogously to an atomic compare-and-exchange operation that potentially changes shared memory, blocking via a futex is an atomic compare-and-block operation.</p>
<p>One use of futexes is for implementing locks. The state of the lock (i.e., acquired or not acquired) can be represented as an atomically accessed flag in shared memory. In the uncontended case, a thread can access or modify the lock state with atomic instructions, for example atomically changing it from not acquired to acquired using an atomic compare-and-exchange instruction. (Such instructions are performed entirely in user mode, and the kernel maintains no information about the lock state.) On the other hand, a thread may be unable to acquire a lock because it is already acquired by another thread. It then may pass the lock's flag as a futex word and the value representing the acquired state as the expected value to a <b>futex</b>() wait operation. This <b>futex</b>() operation will block if and only if the lock is still acquired (i.e., the value in the futex word still matches the &quot;acquired state&quot;). When releasing the lock, a thread has to first reset the lock state to not acquired and then execute a futex operation that wakes threads blocked on the lock flag used as a futex word (this can be further optimized to avoid unnecessary wake-ups). See <b><a href="/docs/linux/man/7-futex/">futex</a></b>(7) for more detail on how to use futexes.</p>
<p>Besides the basic wait and wake-up futex functionality, there are further futex operations aimed at supporting more complex use cases.</p>
<p>Note that no explicit initialization or destruction is necessary to use futexes; the kernel maintains a futex (i.e., the kernel-internal implementation artifact) only while operations such as <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const) are being performed on a particular futex word.</p> <h3>Arguments</h3>
<p>The <i>uaddr</i> argument points to the futex word. On all platforms, futexes are four-byte integers that must be aligned on a four-byte boundary. The operation to perform on the futex is specified in the <i>op</i> argument.</p> <h3>Futex operations</h3>
<p>The <i>op</i> argument consists of two parts: a command that specifies the operation to be performed, bitwise ORed with zero or more options that modify the behavior of the operation. The options that may be included in <i>op</i> are as follows:</p>
<dl> 
<dt><b>FUTEX_PRIVATE_FLAG</b> (since Linux 2.6.22)</dt> 
<dd>This option bit can be employed with all futex operations. It tells the kernel that the futex is process-private and not shared with another process (i.e., it is being used for synchronization only between threads of the same process). This allows the kernel to make some additional performance optimizations.</dd>
<dd>As a convenience, <i>&lt;linux/futex.h&gt;</i> defines a set of constants with the suffix <b>_PRIVATE</b> that are equivalents of all of the operations listed below, but with the <b>FUTEX_PRIVATE_FLAG</b> ORed into the constant value. Thus, there are <b>FUTEX_WAIT_PRIVATE</b>, <b>FUTEX_WAKE_PRIVATE</b>, and so on.</dd></dl>
<dl> 
<dt><b>FUTEX_CLOCK_REALTIME</b> (since Linux 2.6.28)</dt> 
<dd>This option bit can be employed only with the <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const), <b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const), (since Linux 4.5) <b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const), and (since Linux 5.14) <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) operations.</dd>
<dd>If this option is set, the kernel measures the <i>timeout</i> against the <b>CLOCK_REALTIME</b> clock.</dd> 
 
<dd>If this option is not set, the kernel measures the <i>timeout</i> against the <b>CLOCK_MONOTONIC</b> clock.</dd></dl>
<p>The operation specified in <i>op</i> is one of the following:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-futex_wait/">FUTEX_WAIT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_wake/">FUTEX_WAKE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_fd/">FUTEX_FD</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_requeue/">FUTEX_REQUEUE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_cmp_requeue/">FUTEX_CMP_REQUEUE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_wake_op/">FUTEX_WAKE_OP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_wake_bitset/">FUTEX_WAKE_BITSET</a></b>(2const)</dt> 

</dl> <h3>Priority-inheritance futexes</h3>
<p>Linux supports priority-inheritance (PI) futexes in order to handle priority-inversion problems that can be encountered with normal futex locks. Priority inversion is the problem that occurs when a high-priority task is blocked waiting to acquire a lock held by a low-priority task, while tasks at an intermediate priority continuously preempt the low-priority task from the CPU. Consequently, the low-priority task makes no progress toward releasing the lock, and the high-priority task remains blocked.</p>
<p>Priority inheritance is a mechanism for dealing with the priority-inversion problem. With this mechanism, when a high-priority task becomes blocked by a lock held by a low-priority task, the priority of the low-priority task is temporarily raised to that of the high-priority task, so that it is not preempted by any intermediate level tasks, and can thus make progress toward releasing the lock. To be effective, priority inheritance must be transitive, meaning that if a high-priority task blocks on a lock held by a lower-priority task that is itself blocked by a lock held by another intermediate-priority task (and so on, for chains of arbitrary length), then both of those tasks (or more generally, all of the tasks in a lock chain) have their priorities raised to be the same as the high-priority task.</p>
<p>From a user-space perspective, what makes a futex PI-aware is a policy agreement (described below) between user space and the kernel about the value of the futex word, coupled with the use of the PI-futex operations described below. (Unlike the other futex operations described above, the PI-futex operations are designed for the implementation of very specific IPC mechanisms.)</p>
<p>The PI-futex operations described below differ from the other futex operations in that they impose policy on the use of the value of the futex word:</p>
<dl> 
<dt>•</dt> 
<dd>If the lock is not acquired, the futex word's value shall be 0.</dd> 
<dt>•</dt> 
<dd>If the lock is acquired, the futex word's value shall be the thread ID (TID; see <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2)) of the owning thread.</dd> 
<dt>•</dt> 
<dd>If the lock is owned and there are threads contending for the lock, then the <b>FUTEX_WAITERS</b> bit shall be set in the futex word's value; in other words, this value is:</dd> 
 
<dd><pre>FUTEX_WAITERS | TID
    </pre> </dd> 
 
<dd>(Note that is invalid for a PI futex word to have no owner and <b>FUTEX_WAITERS</b> set.)</dd>
</dl>
<p>With this policy in place, a user-space application can acquire an unacquired lock or release a lock using atomic instructions executed in user mode (e.g., a compare-and-swap operation such as <i>cmpxchg</i> on the x86 architecture). Acquiring a lock simply consists of using compare-and-swap to atomically set the futex word's value to the caller's TID if its previous value was 0. Releasing a lock requires using compare-and-swap to set the futex word's value to 0 if the previous value was the expected TID.</p>
<p>If a futex is already acquired (i.e., has a nonzero value), waiters must employ the <b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const) or <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const) operations to acquire the lock. If other threads are waiting for the lock, then the <b>FUTEX_WAITERS</b> bit is set in the futex value; in this case, the lock owner must employ the <b><a href="/docs/linux/man/2-futex_unlock_pi/">FUTEX_UNLOCK_PI</a></b>(2const) operation to release the lock.</p>
<p>In the cases where callers are forced into the kernel (i.e., required to perform a <b>futex</b>() call), they then deal directly with a so-called RT-mutex, a kernel locking mechanism which implements the required priority-inheritance semantics. After the RT-mutex is acquired, the futex value is updated accordingly, before the calling thread returns to user space.</p>
<p>It is important to note that the kernel will update the futex word's value prior to returning to user space. (This prevents the possibility of the futex word's value ending up in an invalid state, such as having an owner but the value being 0, or having waiters but not having the <b>FUTEX_WAITERS</b> bit set.)</p>
<p>If a futex has an associated RT-mutex in the kernel (i.e., there are blocked waiters) and the owner of the futex/RT-mutex dies unexpectedly, then the kernel cleans up the RT-mutex and hands it over to the next waiter. This in turn requires that the user-space value is updated accordingly. To indicate that this is required, the kernel sets the <b>FUTEX_OWNER_DIED</b> bit in the futex word along with the thread ID of the new owner. User space can detect this situation via the presence of the <b>FUTEX_OWNER_DIED</b> bit and is then responsible for cleaning up the stale state left over by the dead owner.</p>
<p>PI futexes are operated on by specifying one of the values listed below in <i>op</i>. Note that the PI futex operations must be used as paired operations and are subject to some additional requirements:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const), <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const), and <b><a href="/docs/linux/man/2-futex_trylock_pi/">FUTEX_TRYLOCK_PI</a></b>(2const) pair with <b><a href="/docs/linux/man/2-futex_unlock_pi/">FUTEX_UNLOCK_PI</a></b>(2const). <b><a href="/docs/linux/man/2-futex_unlock_pi/">FUTEX_UNLOCK_PI</a></b>(2const) must be called only on a futex owned by the calling thread, as defined by the value policy, otherwise the error <b>EPERM</b> results.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const) pairs with <b><a href="/docs/linux/man/2-futex_cmp_requeue_pi/">FUTEX_CMP_REQUEUE_PI</a></b>(2const). This must be performed from a non-PI futex to a distinct PI futex (or the error <b>EINVAL</b> results). Additionally, the number of waiters to be woken must be 1 (or the error <b>EINVAL</b> results).</dd>
</dl>
<p>The PI futex operations are as follows:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-futex_lock_pi/">FUTEX_LOCK_PI</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_trylock_pi/">FUTEX_TRYLOCK_PI</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_unlock_pi/">FUTEX_UNLOCK_PI</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_cmp_requeue_pi/">FUTEX_CMP_REQUEUE_PI</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const)</dt> 

</dl>
<p>The <b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const) and <b><a href="/docs/linux/man/2-futex_cmp_requeue_pi/">FUTEX_CMP_REQUEUE_PI</a></b>(2const) were added to support a fairly specific use case: support for priority-inheritance-aware POSIX threads condition variables. The idea is that these operations should always be paired, in order to ensure that user space and the kernel remain in sync. Thus, in the <b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const) operation, the user-space application pre-specifies the target of the requeue that takes place in the <b><a href="/docs/linux/man/2-futex_cmp_requeue_pi/">FUTEX_CMP_REQUEUE_PI</a></b>(2const) operation.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>The return value on success depends on the operation.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>No read access to the memory of a futex word.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>uaddr</i> did not point to a valid user-space address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>uaddr</i> does not point to a valid object—that is, the address is not four-byte-aligned.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>Invalid operation specified in <i>op</i>.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The <b>FUTEX_CLOCK_REALTIME</b> option was specified in <i>op</i>, but the accompanying operation was neither <b><a href="/docs/linux/man/2-futex_wait_bitset/">FUTEX_WAIT_BITSET</a></b>(2const), <b><a href="/docs/linux/man/2-futex_wait_requeue_pi/">FUTEX_WAIT_REQUEUE_PI</a></b>(2const), nor <b><a href="/docs/linux/man/2-futex_lock_pi2/">FUTEX_LOCK_PI2</a></b>(2const).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.0.</p>
<p>Initial futex support was merged in Linux 2.5.7 but with different semantics from what was described above. A four-argument system call with the semantics described in this page was introduced in Linux 2.5.40. A fifth argument was added in Linux 2.5.70, and a sixth argument was added in Linux 2.6.7.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates use of futexes in a program where a parent process and a child process use a pair of futexes located inside a shared anonymous mapping to synchronize access to a shared resource: the terminal. The two processes each write <i>nloops</i> (a command-line argument that defaults to 5 if omitted) messages to the terminal and employ a synchronization protocol that ensures that they alternate in writing messages. Upon running this program we see output such as the following:</p>

<pre>$<b> ./futex_demo</b>;
Parent (18534) 0
Child  (18535) 0
Parent (18534) 1
Child  (18535) 1
Parent (18534) 2
Child  (18535) 2
Parent (18534) 3
Child  (18535) 3
Parent (18534) 4
Child  (18535) 4
</pre><h3>Program source</h3>

<pre>/* futex_demo.c
   Usage: futex_demo [nloops]
                    (Default: 5)
   Demonstrate the use of futexes in a program where parent and child
   use a pair of futexes located inside a shared anonymous mapping to
   synchronize access to a shared resource: the terminal.  The two
   processes each write 'num-loops' messages to the terminal and employ
   a synchronization protocol that ensures that they alternate in
   writing messages.
*/
#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;linux/futex.h&gt;
#include &lt;stdatomic.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;unistd.h&gt;
static uint32_t *futex1, *futex2, *iaddr;
static int
futex(uint32_t *uaddr, int op, uint32_t val,
      const struct timespec *timeout, uint32_t *uaddr2, uint32_t val3)
{
    return syscall(SYS_futex, uaddr, op, val,
                   timeout, uaddr2, val3);
}
/* Acquire the futex pointed to by 'futexp': wait for its value to
   become 1, and then set the value to 0.  */
static void
fwait(uint32_t *futexp)
{
    long            s;
    const uint32_t  one = 1;
    /* atomic_compare_exchange_strong(ptr, oldval, newval)
       atomically performs the equivalent of:
           if (*ptr == *oldval)
               *ptr = newval;
       It returns true if the test yielded true and *ptr was updated.  */
    for (;;) {
        /* Is the futex available? */
        if (atomic_compare_exchange_strong(futexp, &amp;one, 0))
            break;      /* Yes */
        /* Futex is not available; wait.  */
        s = futex(futexp, FUTEX_WAIT, 0, NULL, NULL, 0);
        if (s == -1 &amp;&amp; errno != EAGAIN)
            err(EXIT_FAILURE, &quot;futex-FUTEX_WAIT&quot;);
    }
}
/* Release the futex pointed to by 'futexp': if the futex currently
   has the value 0, set its value to 1 and then wake any futex waiters,
   so that if the peer is blocked in fwait(), it can proceed.  */
static void
fpost(uint32_t *futexp)
{
    long            s;
    const uint32_t  zero = 0;
    /* atomic_compare_exchange_strong() was described
       in comments above.  */
    if (atomic_compare_exchange_strong(futexp, &amp;zero, 1)) {
        s = futex(futexp, FUTEX_WAKE, 1, NULL, NULL, 0);
        if (s  == -1)
            err(EXIT_FAILURE, &quot;futex-FUTEX_WAKE&quot;);
    }
}
int
main(int argc, char *argv[])
{
    pid_t         childPid;
    unsigned int  nloops;
    setbuf(stdout, NULL);
    nloops = (argc &gt; 1) ? atoi(argv[1]) : 5;
    /* Create a shared anonymous mapping that will hold the futexes.
       Since the futexes are being shared between processes, we
       subsequently use the &quot;shared&quot; futex operations (i.e., not the
       ones suffixed &quot;_PRIVATE&quot;).  */
    iaddr = mmap(NULL, sizeof(*iaddr) * 2, PROT_READ | PROT_WRITE,
                 MAP_ANONYMOUS | MAP_SHARED, -1, 0);
    if (iaddr == MAP_FAILED)
        err(EXIT_FAILURE, &quot;mmap&quot;);
    futex1 = &amp;iaddr[0];
    futex2 = &amp;iaddr[1];
    *futex1 = 0;        /* State: unavailable */
    *futex2 = 1;        /* State: available */
    /* Create a child process that inherits the shared anonymous
       mapping.  */
    childPid = fork();
    if (childPid == -1)
        err(EXIT_FAILURE, &quot;fork&quot;);
    if (childPid == 0) {        /* Child */
        for (unsigned int j = 0; j &lt; nloops; j++) {
            fwait(futex1);
            printf(&quot;Child  (%jd) %u\n&quot;, (intmax_t) getpid(), j);
            fpost(futex2);
        }
        exit(EXIT_SUCCESS);
    }
    /* Parent falls through to here.  */
    for (unsigned int j = 0; j &lt; nloops; j++) {
        fwait(futex2);
        printf(&quot;Parent (%jd) %u\n&quot;, (intmax_t) getpid(), j);
        fpost(futex1);
    }
    wait(NULL);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-get_robust_list/">get_robust_list</a></b>(2), <b><a href="/docs/linux/man/2-restart_syscall/">restart_syscall</a></b>(2), <b>pthread_mutexattr_getprotocol</b>(3), <b><a href="/docs/linux/man/7-futex/">futex</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
<p>The following kernel source files:</p>
<dl> 
<dt>•</dt> 
<dd><i>Documentation/locking/pi-futex.rst</i></dd> 
<dt>•</dt> 
<dd><i>Documentation/locking/futex-requeue-pi.rst</i></dd> 
<dt>•</dt> 
<dd><i>Documentation/locking/rt-mutex.rst</i></dd> 
<dt>•</dt> 
<dd><i>Documentation/locking/rt-mutex-design.rst</i></dd> 
<dt>•</dt> 
<dd><i>Documentation/robust-futex-ABI.rst</i></dd>
</dl>
<p>Franke, H., Russell, R., and Kirwood, M., 2002. <br/> <a href="http://kernel.org/doc/ols/2002/ols2002-pages-479-495.pdf"><i>Fuss, Futexes and Furwocks: Fast Userlevel Locking in Linux</i></a> (from proceedings of the Ottawa Linux Symposium 2002).</p>
<p>Hart, D., 2009. <a href="http://lwn.net/Articles/360699/"><i>A futex overview and update</i></a>.</p>
<p>Hart, D. and Guniguntala, D., 2009. <a href="http://lwn.net/images/conf/rtlws11/papers/proc/p10.pdf"><i>Requeue-PI: Making glibc Condvars PI-Aware</i></a> (from proceedings of the 2009 Real-Time Linux Workshop).</p>
<p>Drepper, U., 2011. <a href="http://www.akkadia.org/drepper/futex.pdf"><i>Futexes Are Tricky</i></a>.</p>
<p>Futex example library, <a href="https://mirrors.kernel.org/pub/linux/kernel/people/rusty/">futex-*.tar.bz2</a>.</p>
