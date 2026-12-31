---

title: "ck_pflock(3)"
name: "ck_pflock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_pflock/"
description: "ck_pflock_init, ck_pflock_write_lock, ck_pflock_write_unlock, ck_pflock_read_lock, ck_pflock_read_unlock – centralized phase-fair reader-writer locks"
---

<p><code>ck_pflock_init</code>, <code>ck_pflock_write_lock</code>, <code>ck_pflock_write_unlock</code>, <code>ck_pflock_read_lock</code>, <code>ck_pflock_read_unlock</code>, – centralized phase-fair reader-writer locks</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_pflock.h&gt;
ck_pflock_t lock = CK_PFLOCK_INITIALIZER;
void
ck_pflock_init(ck_pflock_t *lock);
void
ck_pflock_write_lock(ck_pflock_t *lock);
void
ck_pflock_write_unlock(ck_pflock_t *lock);
void
ck_pflock_read_lock(ck_pflock_t *lock);
void
ck_pflock_read_unlock(ck_pflock_t *lock);</code></pre><h2>DESCRIPTION</h2>
<p>This is a centralized phase-fair reader-writer lock. It requires little space overhead and has a low latency fast path.</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_pflock.h&gt;

static ck_pflock_t lock = CK_TFLOCK_INITIALIZER;

static void
reader(void)
{

	for (;;) {
		ck_pflock_read_lock(&amp;lock);
		/* Read-side critical section. */
		ck_pflock_read_unlock(&amp;lock);
	}

	return;
}

static void
writer(void)
{

	for (;;) {
		ck_pflock_write_lock(&amp;lock);
		/* Write-side critical section. */
		ck_pflock_write_unlock(&amp;lock);
	}

	return;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_brlock/">ck_brlock</a>(3), <a href="/docs/linux/man/3-ck_rwlock/">ck_rwlock</a>(3), <a href="/docs/linux/man/3-ck_tflock/">ck_tflock</a>(3), <a href="/docs/linux/man/3-ck_swlock/">ck_swlock</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
