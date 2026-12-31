---
title: "ck_cohort_init(3)"
name: "ck_cohort_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_cohort_init/"
description: "CK_COHORT_INIT – initialize instance of a cohort type"
---

<p><code>CK_COHORT_INIT</code> – initialize instance of a cohort type</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_COHORT_INIT(COHORT_NAME cohort_name, COHORT *cohort, void *global_lock, void *local_lock, unsigned int pass_limit);</code></pre><h2>DESCRIPTION</h2>
<p>Until a cohort instance is initialized using the CK_COHORT_INIT macro, any operations involving it will have undefined behavior. After this macro has been called, the cohort pointed to by the <var>cohort</var> argument will use the lock pointed to by <var>global_lock</var> as its global lock and the lock pointed to by <var>local_lock</var> as its local lock.</p>
<p>The cohort will relinquish its global lock after <var>pass_limit</var> consecutive acquisitions of its local lock, even if there are other threads waiting. If you are unsure of a value to use for the <var>pass_limit</var> argument, you should use CK_COHORT_DEFAULT_LOCAL_PASS_LIMIT.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_cohort/">ck_cohort</a>(3), <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_instance/">CK_COHORT_INSTANCE</a>(3), CK_COHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_cohort_lock/">CK_COHORT_LOCK</a>(3), <a href="/docs/linux/man/3-ck_cohort_unlock/">CK_COHORT_UNLOCK</a>(3), CK_COHORT_LOCKED(3), <a href="/docs/linux/man/3-ck_cohort_trylock/">CK_COHORT_TRYLOCK</a>(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
