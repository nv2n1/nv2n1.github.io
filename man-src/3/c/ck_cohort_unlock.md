---
title: "ck_cohort_unlock(3)"
name: "ck_cohort_unlock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_cohort_unlock/"
description: "CK_COHORT_UNLOCK – release cohort lock"
---

<p><code>CK_COHORT_UNLOCK</code> – release cohort lock</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_COHORT_UNLOCK(COHORT_NAME cohort_name, COHORT *cohort, void *global_context, void *local_context);</code></pre><h2>DESCRIPTION</h2>
<p>This call instructs <var>cohort</var> to relinquish its local lock and potentially its global lock as well. <var>global_context</var> will be passed as the second argument to the function that was provided as the <var>global_lock_method</var> argument to CK_COHORT_PROTOTYPE if that method is called, and <var>local_context</var> will be passed to the function specified by <var>local_lock_method</var></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_cohort/">ck_cohort</a>(3), <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_instance/">CK_COHORT_INSTANCE</a>(3), CK_COHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_cohort_init/">CK_COHORT_INIT</a>(3), <a href="/docs/linux/man/3-ck_cohort_lock/">CK_COHORT_LOCK</a>(3), CK_COHORT_LOCKED(3), <a href="/docs/linux/man/3-ck_cohort_trylock/">CK_COHORT_TRYLOCK</a>(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
