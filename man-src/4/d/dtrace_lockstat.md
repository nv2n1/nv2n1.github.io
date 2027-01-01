---
title: "dtrace_lockstat(4)"
name: "dtrace_lockstat"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dtrace_lockstat/"
description: "dtrace_lockstat – a DTrace provider for tracing CPU scheduling events"
---

<p><code>dtrace_lockstat</code> – a DTrace provider for tracing CPU scheduling events</p> <h2>SYNOPSIS</h2>
<pre><code>lockstat:::adaptive-acquire(struct mtx *);
lockstat:::adaptive-release(struct mtx *);
lockstat:::adaptive-spin(struct mtx *, uint64_t);
lockstat:::adaptive-block(struct mtx *, uint64_t);
lockstat:::spin-acquire(struct mtx *);
lockstat:::spin-release(struct mtx *);
lockstat:::spin-spin(struct mtx *, uint64_t);
lockstat:::rw-acquire(struct rwlock *, int);
lockstat:::rw-release(struct rwlock *, int);
lockstat:::rw-block(struct rwlock *, uint64_t, int, int, int);
lockstat:::rw-spin(struct rwlock *, uint64_t);
lockstat:::rw-upgrade(struct rwlock *);
lockstat:::rw-downgrade(struct rwlock *);
lockstat:::sx-acquire(struct sx *, int);
lockstat:::sx-release(struct sx *, int);
lockstat:::sx-block(struct sx *, uint64_t, int, int, int);
lockstat:::sx-spin(struct sx *, uint64_t);
lockstat:::sx-upgrade(struct sx *);
lockstat:::sx-downgrade(struct sx *);
lockstat:::lockmgr-acquire(struct lock *, int);
lockstat:::lockmgr-release(struct lock *, int);
lockstat:::lockmgr-disown(struct lock *, int);
lockstat:::lockmgr-block(struct lock *, uint64_t, int, int, int);
lockstat:::lockmgr-upgrade(struct lock *);
lockstat:::lockmgr-downgrade(struct lock *);
lockstat:::thread-spin(struct mtx *, uint64);</code></pre><h2>DESCRIPTION</h2>
<p>The DTrace <code>lockstat</code> provider allows the tracing of events related to locking on FreeBSD.</p>
<p>The <code>dtrace_lockstat</code> provider contains DTrace probes for inspecting kernel lock state transitions. Probes exist for the lockmgr(9), mutex(9), rwlock(9), and sx(9) lock types. The lockstat(1) utility can be used to collect and display data collected from the <code>dtrace_lockstat</code> provider. Each type of lock has <code>acquire</code>() and <code>release</code>() probes which expose the lock structure being operated upon, as well as probes which fire when a thread contends with other threads for ownership of a lock.</p>
<p>The <code>lockstat:::adaptive-acquire</code>() and <code>lockstat:::adaptive-release</code>() probes fire when an <code>MTX_DEF</code> mutex(9) is acquired and released, respectively. The only argument is a pointer to the lock structure which describes the lock being acquired or released.</p>
<p>The <code>lockstat:::adaptive-spin</code>() probe fires when a thread spins while waiting for a <code>MTX_DEF</code> mutex(9) to be released by another thread. The first argument is a pointer to the lock structure that describes the lock and the second argument is the amount of time, in nanoseconds, that the mutex spent spinning. The <code>lockstat:::adaptive-block</code>() probe fires when a thread takes itself off the CPU while trying to acquire an <code>MTX_DEF</code> mutex(9) that is owned by another thread. The first argument is a pointer to the lock structure that describes the lock and the second argument is the length of time, in nanoseconds, that the waiting thread was blocked. The <code>lockstat:::adaptive-block</code>() and <code>lockstat:::adaptive-spin</code>() probes fire only after the lock has been successfully acquired, and in particular, after the <code>lockstat:::adaptive-acquire</code>() probe fires.</p>
<p>The <code>lockstat:::spin-acquire</code>() and <code>lockstat:::spin-release</code>() probes fire when a <code>MTX_SPIN</code> mutex(9) is acquired or released, respectively. The only argument is a pointer to the lock structure which describes the lock being acquired or released.</p>
<p>The <code>lockstat:::spin-spin</code>() probe fires when a thread spins while waiting for a <code>MTX_SPIN</code> mutex(9) to be released by another thread. The first argument is a pointer to the lock structure that describes the lock and the second argument is the length of the time spent spinning, in nanoseconds. The <code>lockstat:::spin-spin</code>() probe fires only after the lock has been successfully acquired, and in particular, after the <code>lockstat:::spin-acquire</code>() probe fires.</p>
<p>The <code>lockstat:::rw-acquire</code>() and <code>lockstat:::rw-release</code>() probes fire when a rwlock(9) is acquired or released, respectively. The first argument is a pointer to the structure which describes the lock being acquired. The second argument is <code>0</code> if the lock is being acquired or released as a writer, and <code>1</code> if it is being acquired or released as a reader. The <code>lockstat:::sx-acquire</code>() and <code>lockstat:::sx-release</code>(), and <code>lockstat:::lockmgr-acquire</code>() and <code>lockstat:::lockmgr-release</code>() probes fire upon the corresponding events for sx(9) and lockmgr(9) locks, respectively. The <code>lockstat:::lockmgr-disown</code>() probe fires when a lockmgr(9) exclusive lock is disowned. In this state, the lock remains exclusively held, but may be released by a different thread. The <code>lockstat:::lockmgr-release</code>() probe does not fire when releasing a disowned lock. The first argument is a pointer to the structure which describes the lock being disowned. The second argument is <code>0</code>, for compatibility with <code>lockstat:::lockmgr-release</code>().</p>
<p>The <code>lockstat:::rw-block</code>(), <code>lockstat:::sx-block</code>(), and <code>lockstat:::lockmgr-block</code>() probes fire when a thread removes itself from the CPU while waiting to acquire a lock of the corresponding type. The <code>lockstat:::rw-spin</code>() and <code>lockstat:::sx-spin</code>() probes fire when a thread spins while waiting to acquire a lock of the corresponding type. All probes take the same set of arguments. The first argument is a pointer to the lock structure that describes the lock. The second argument is the length of time, in nanoseconds, that the waiting thread was off the CPU or spinning for the lock. The third argument is <code>0</code> if the thread is attempting to acquire the lock as a writer, and <code>1</code> if the thread is attempting to acquire the lock as a reader. The fourth argument is <code>0</code> if the thread is waiting for a reader to release the lock, and <code>1</code> if the thread is waiting for a writer to release the lock. The fifth argument is the number of readers that held the lock when the thread first attempted to acquire the lock. This argument will be <code>0</code> if the fourth argument is <code>1</code>.</p>
<p>The <code>lockstat:::lockmgr-upgrade</code>(), <code>lockstat:::rw-upgrade</code>(), and <code>lockstat:::sx-upgrade</code>() probes fire when a thread successfully upgrades a held lockmgr(9), rwlock(9), or sx(9) shared/reader lock to an exclusive/writer lock. The only argument is a pointer to the structure which describes the lock being acquired. The <code>lockstat:::lockmgr-downgrade</code>(), <code>lockstat:::rw-downgrade</code>(), and <code>lockstat:::sx-downgrade</code>() probes fire when a thread downgrades a held lockmgr(9), rwlock(9), or sx(9) exclusive/writer lock to a shared/reader lock.</p>
<p>The <code>lockstat:::thread-spin</code>() probe fires when a thread spins on a thread lock, which is a specialized <code>MTX_SPIN</code> mutex(9). The first argument is a pointer to the structure that describes the lock and the second argument is the length of time, in nanoseconds, that the thread was spinning.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dtrace/">dtrace</a>(1), lockstat(1), locking(9), mutex(9), rwlock(9), SDT(9), sx(9)</p> <h2>HISTORY</h2>
<p>The <code>dtrace_lockstat</code> provider first appeared in Solaris. The FreeBSD implementation of the <code>dtrace_lockstat</code> provider first appeared in FreeBSD 9.</p> <h2>AUTHORS</h2>
<p>This manual page was written by George V. Neville-Neil &lt;<a href="mailto:gnn@FreeBSD.org">gnn@FreeBSD.org</a>&gt; and Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Probes for rmlock(9) locks have not yet been added.</p>
