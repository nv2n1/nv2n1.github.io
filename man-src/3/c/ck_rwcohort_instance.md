---
title: "ck_rwcohort_instance(3)"
name: "ck_rwcohort_instance"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rwcohort_instance/"
description: "CK_RWCOHORT_INSTANCE – declare an instance of a cohort-based reader-writer lock type"
---

<p><code>CK_RWCOHORT_INSTANCE</code> – declare an instance of a cohort-based reader-writer lock type</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_RWCOHORT_NEUTRAL_INSTANCE(COHORT_NAME cohort_name);
CK_RWCOHORT_RP_INSTANCE(COHORT_NAME cohort_name);
CK_RWCOHORT_WP_INSTANCE(COHORT_NAME cohort_name);</code></pre><h2>DESCRIPTION</h2>
<p>The user must use this macro to declare instances of lock types that they have defined using the <a href="/docs/linux/man/3-ck_rwcohort_prototype/">CK_RWCOHORT_PROTOTYPE</a>(3) macro. The cohort_name must be the same as the one used in the prototype macro. For instance, if CK_RWCOHORT_PROTOTYPE was called with the name &quot;foo&quot;, the CK_RWCOHORT_INSTANCE macro should be called as <br/> CK_RWCOHORT_INSTANCE(foo) cohort;</p>
<p>This macro should also be used when allocating memory for cohorts. For instance, to allocate a block of 4 cohorts: <br/> CK_RWCOHORT_WP_INSTANCE(foo) *cohorts = malloc(4 * sizeof(CK_RWCOHORT_WP_INSTANCE(foo)));</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rwcohort/">ck_rwcohort</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_prototype/">CK_RWCOHORT_PROTOTYPE</a>(3), CK_RWCOHORT_TRYLOCK_PROTOTYPE(3), <a href="/docs/linux/man/3-ck_rwcohort_instance/">CK_RWCOHORT_INSTANCE</a>(3), CK_RWCOHORT_INITIALIZER(3), CK_RWCOHORT_LOCK(3), CK_RWCOHORT_UNLOCK(3), CK_RWCOHORT_LOCKED(3), CK_RWCOHORT_TRYLOCK(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
