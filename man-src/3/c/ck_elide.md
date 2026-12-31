---

title: "ck_elide(3)"
name: "ck_elide"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_elide/"
description: "CK_ELIDE_PROTOTYPE, CK_ELIDE_LOCK_ADAPTIVE, CK_ELIDE_UNLOCK_ADAPTIVE, CK_ELIDE_LOCK, CK_ELIDE_UNLOCK, CK_ELIDE_TRYLOCK_PROTOTYPE, CK_ELIDE_TRYLOCK – lock elision wrappers"
---

<p><code>CK_ELIDE_PROTOTYPE</code>, <code>CK_ELIDE_LOCK_ADAPTIVE</code>, <code>CK_ELIDE_UNLOCK_ADAPTIVE</code>, <code>CK_ELIDE_LOCK</code>, <code>CK_ELIDE_UNLOCK</code>, <code>CK_ELIDE_TRYLOCK_PROTOTYPE</code>, <code>CK_ELIDE_TRYLOCK</code> – lock elision wrappers</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_elide.h&gt;
ck_elide_stat_t stat = CK_ELIDE_STAT_INITIALIZER;
void
ck_elide_stat_init(ck_elide_stat_t *);
struct ck_elide_config config = CK_ELIDE_CONFIG_DEFAULT_INITIALIZER;
struct ck_elide_config {
	unsigned short skip_busy;
	short retry_busy;
	unsigned short skip_other;
	short retry_other;
	unsigned short skip_conflict;
	short retry_conflict;
};
CK_ELIDE_PROTOTYPE(NAME, TYPE, LOCK_PREDICATE, LOCK_FUNCTION, UNLOCK_PREDICATE, UNLOCK_FUNCTION);
CK_ELIDE_LOCK_ADAPTIVE(NAME, ck_elide_stat_t *, struct ck_elide_config *, TYPE *);
CK_ELIDE_UNLOCK_ADAPTIVE(NAME, ck_elide_stat_t *, TYPE *);
CK_ELIDE_LOCK(NAME, TYPE *);
CK_ELIDE_UNLOCK(NAME, TYPE *);
CK_ELIDE_TRYLOCK_PROTOTYPE(NAME, TYPE, LOCK_PREDICATE, TRYLOCK_FUNCTION);</code></pre><h2>DESCRIPTION</h2>
<p>These macros implement lock elision wrappers for a user-specified single-argument lock interface. The wrappers will attempt to elide lock acquisition, allowing concurrent execution of critical sections that do not issue conflicting memory operations. If any threads have successfully elided a lock acquisition, conflicting memory operations will roll-back any side-effects of the critical section and force every thread to retry the lock acquisition regularly.</p>
<p><code>CK_ELIDE_LOCK</code>(), <code>CK_ELIDE_UNLOCK</code>(), <code>CK_ELIDE_LOCK_ADAPTIVE</code>(), and <code>CK_ELIDE_UNLOCK_ADAPTIVE</code>() macros require a previous <code>CK_ELIDE_PROTOTYPE</code>() with the same <var>NAME</var>. Elision is attempted if the <var>LOCK_PREDICATE</var> function returns false. If <var>LOCK_PREDICATE</var> returns true then elision is aborted and <var>LOCK_FUNCTION</var> is executed instead. If any threads are in an elided critical section, <var>LOCK_FUNCTION</var> must force them to rollback through a conflicting memory operation. The <var>UNLOCK_PREDICATE</var> function must return true if the lock is acquired by the caller, meaning that the lock was not successfully elided. If <var>UNLOCK_PREDICATE</var> returns true, then the <var>UNLOCK_FUNCTION</var> is executed. If RTM is unsupported (no CK_F_PR_RTM macro) then <code>CK_ELIDE_LOCK</code>() and <code>CK_ELIDE_LOCK_ADAPTIVE</code>() will immediately call <code>LOCK_FUNCTION</code>(). <code>CK_ELIDE_UNLOCK</code>() and <code>CK_ELIDE_UNLOCK_ADAPTIVE</code>() will immediately call <code>UNLOCK_FUNCTION</code>().</p>
<p><code>CK_ELIDE_TRYLOCK</code>() requires a previous <code>CK_ELIDE_TRYLOCK_PROTOTYPE</code>() with the same name. Elision is attempted if the <var>LOCK_PREDICATE</var> function returns false. If <var>LOCK_PREDICATE</var> returns true or if elision fails then the operation is aborted. If RTM is unsupported (no CK_F_PR_RTM macro) then <code>CK_ELIDE_TRYLOCK</code>() will immediately call <code>TRYLOCK_FUNCTION</code>().</p>
<p><code>CK_ELIDE_LOCK_ADAPTIVE</code>() and <code>CK_ELIDE_UNLOCK_ADAPTIVE</code>() will adapt the elision behavior associated with lock operations according to the run-time behavior of the program. This behavior is defined by the ck_elide_config structure pointer passed to <code>CK_ELIDE_LOCK_ADAPTIVE</code>(). A thread-local ck_elide_stat structure must be passed to both <code>CK_ELIDE_LOCK_ADAPTIVE</code>() and <code>CK_ELIDE_UNLOCK_ADAPTIVE</code>(). This structure is expected to be unique for different workloads, may not be re-used in recursive acquisitions and must match the lifetime of the lock it is associated with. It is safe to mix adaptive calls with best-effort calls.</p>
<p>Both ck_spinlock.h and ck_rwlock.h define ck_elide wrappers under the ck_spinlock and ck_rwlock namespace, respectively.</p> <h2>EXAMPLES</h2>
<p>This example utilizes built-in lock elision facilities in ck_rwlock and ck_spinlock.</p> <pre>#include &lt;ck_rwlock.h&gt;
#include &lt;ck_spinlock.h&gt;

static ck_rwlock_t rw = CK_RWLOCK_INITIALIZER;
static struct ck_elide_config rw_config =
    CK_ELIDE_CONFIG_DEFAULT_INITIALIZER;
static __thread ck_elide_stat_t rw_stat =
    CK_ELIDE_STAT_INITIALIZER;

static ck_spinlock_t spinlock = CK_SPINLOCK_INITIALIZER;
static struct ck_elide_config spinlock_config =
    CK_ELIDE_CONFIG_DEFAULT_INITIALIZER;
static __thread ck_elide_stat_t spinlock_stat =
    CK_ELIDE_STAT_INITIALIZER;

void
function(void)
{

	/* Lock-unlock write-side lock in weak best-effort manner. */
	CK_ELIDE_LOCK(ck_rwlock_write, &amp;rw);
	CK_ELIDE_UNLOCK(ck_rwlock_write, &amp;rw);

	/* Attempt to acquire the write-side lock. */
	if (CK_ELIDE_TRYLOCK(ck_rwlock_write, &amp;rw) == true)
		CK_ELIDE_UNLOCK(ck_rwlock_write, &amp;rw);

	/* Lock-unlock read-side lock in weak best-effort manner. */
	CK_ELIDE_LOCK(ck_rwlock_read, &amp;rw);
	CK_ELIDE_UNLOCK(ck_rwlock_read, &amp;rw);

	/* Attempt to acquire the read-side lock. */
	if (CK_ELIDE_TRYLOCK(ck_rwlock_read, &amp;rw) == true)
		CK_ELIDE_UNLOCK(ck_rwlock_read, &amp;rw);

	/* Lock-unlock write-side lock in an adaptive manner. */
	CK_ELIDE_LOCK_ADAPTIVE(ck_rwlock_write, &amp;rw_stat,
	    &amp;rw_config, &amp;rw);
	CK_ELIDE_UNLOCK_ADAPTIVE(ck_rwlock_write, &amp;rw_stat,
	    &amp;rw_config, &amp;rw);

	/* Lock-unlock read-side lock in an adaptive manner. */
	CK_ELIDE_LOCK_ADAPTIVE(ck_rwlock_read, &amp;rw_stat,
	    &amp;rw_config, &amp;rw);
	CK_ELIDE_UNLOCK_ADAPTIVE(ck_rwlock_read, &amp;rw_stat,
	    &amp;rw_config, &amp;rw);

	/* Lock-unlock spinlock in weak best-effort manner. */
	CK_ELIDE_LOCK(ck_spinlock, &amp;spinlock);
	CK_ELIDE_UNLOCK(ck_spinlock, &amp;spinlock);

	/* Attempt to acquire the lock. */
	if (CK_ELIDE_TRYLOCK(ck_spinlock, &amp;lock) == true)
		CK_ELIDE_UNLOCK(ck_spinlock, &amp;spinlock);

	/* Lock-unlock spinlock in an adaptive manner. */
	CK_ELIDE_LOCK_ADAPTIVE(ck_spinlock, &amp;spinlock_stat,
	    &amp;spinlock_config, &amp;spinlock);
	CK_ELIDE_UNLOCK_ADAPTIVE(ck_spinlock, &amp;spinlock_stat,
	    &amp;spinlock_config, &amp;spinlock);
}</pre> <p>In this example, user-defined locking functions are provided an elision implementation.</p> <pre>/* Assume lock_t has been previously defined. */
#include &lt;ck_elide.h&gt;

/*
 * This function returns true if the lock is unavailable at the time
 * it was called or false if the lock is available.
 */
bool is_locked(lock_t *);

/*
 * This function acquires the supplied lock.
 */
void lock(lock_t *);

/*
 * This function releases the lock.
 */
void unlock(lock_t *);

CK_ELIDE_PROTOTYPE(my_lock, lock_t, is_locked, lock, is_locked, unlock)

static lock_t lock;

void
function(void)
{

	CK_ELIDE_LOCK(my_lock, &amp;lock);
	CK_ELIDE_UNLOCK(my_lock, &amp;lock);
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rwlock/">ck_rwlock</a>(3), <a href="/docs/linux/man/3-ck_spinlock/">ck_spinlock</a>(3)</p>
<p>Ravi Rajwar and James R. Goodman. 2001. Speculative lock elision: enabling highly concurrent multithreaded execution. In Proceedings of the 34th annual ACM/IEEE international symposium on Microarchitecture (MICRO 34). IEEE Computer Society, Washington, DC, USA, 294-305.</p>
<p>Additional information available at http://en.wikipedia.org/wiki/Transactional_Synchronization_Extensions and http://concurrencykit.org/</p>
