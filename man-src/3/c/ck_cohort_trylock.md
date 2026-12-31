---
title: "ck_cohort_trylock(3)"
name: "ck_cohort_trylock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_cohort_trylock/"
description: "CK_COHORT_TRYLOCK – try to acquire cohort lock"
---

<p><code>CK_COHORT_TRYLOCK</code> – try to acquire cohort lock</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_COHORT_TRYLOCK(COHORT_NAME cohort_name, COHORT *cohort, void *global_trylock_context, void *local_trylock_context, void *lock_unlock_context);</code></pre><h2>DESCRIPTION</h2>
<p>This call attempts to acquire both the local and global (if necessary) locks from <var>cohort</var>. It can only be used with cohort types that were defined using the <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3) macro. The call will not block and will return a bool that will evaluate to true iff the cohort was successfully acquired. <var>global_trylock_context</var> will be passed as the second argument to the function that was provided as the <var>global_trylock_method</var> argument to CK_COHORT_TRYLOCK_PROTOTYPE if that method is called, and <var>local_trylock_context</var> will be passed to the function specified by <var>local_trylock_method</var>. If the global lock acquisition fails, then the cohort will immediately release its local lock as well, and <var>local_unlock_context</var> will be passed to the function specified by <var>local_unlock_method</var> when this call is made.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_cohort/">ck_cohort</a>(3), <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_instance/">CK_COHORT_INSTANCE</a>(3), CK_COHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_cohort_init/">CK_COHORT_INIT</a>(3), <a href="/docs/linux/man/3-ck_cohort_lock/">CK_COHORT_LOCK</a>(3), <a href="/docs/linux/man/3-ck_cohort_unlock/">CK_COHORT_UNLOCK</a>(3), CK_COHORT_LOCKED(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
