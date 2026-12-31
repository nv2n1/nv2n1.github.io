---
title: "ck_rwcohort_init(3)"
name: "ck_rwcohort_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rwcohort_init/"
description: "CK_RWCOHORT_INIT – initialize instance of a cohort-based reader-writer lock type"
---

<p><code>CK_RWCOHORT_INIT</code> – initialize instance of a cohort-based reader-writer lock type</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rwcohort.h&gt;
CK_RWCOHORT_NEUTRAL_INIT(COHORT_NAME cohort_name, LOCK *lock);
CK_RWCOHORT_RP_INIT(COHORT_NAME cohort_name, LOCK *lock, unsigned int wait_limit);
CK_RWCOHORT_WP_INIT(COHORT_NAME cohort_name, LOCK *lock, unsigned int wait_limit);</code></pre><h2>DESCRIPTION</h2>
<p>This macro initializes the lock instance pointed to by the <var>lock</var> argument. Until a lock instance is initialized using the CK_RWCOHORT_INIT macro, any operations involving it will have undefined behavior. Note that the <var>wait_limit</var> argument should only be used with reader-preference or writer-preference locks. For neutral locks, this argument should be excluded. If you are unsure of a value to use for the <var>wait_limit</var> argument, you should use CK_RWCOHORT_STRATEGY_DEFAULT_LOCAL_WAIT_LIMIT.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rwcohort/">ck_rwcohort</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_prototype/">CK_RWCOHORT_PROTOTYPE</a>(3), CK_RWCOHORT_TRYLOCK_PROTOTYPE(3), <a href="/docs/linux/man/3-ck_rwcohort_instance/">CK_RWCOHORT_INSTANCE</a>(3), CK_RWCOHORT_INITIALIZER(3), CK_RWCOHORT_LOCK(3), CK_RWCOHORT_UNLOCK(3), CK_RWCOHORT_LOCKED(3), CK_RWCOHORT_TRYLOCK(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
