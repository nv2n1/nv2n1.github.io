---
title: "ck_cohort_instance(3)"
name: "ck_cohort_instance"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_cohort_instance/"
description: "CK_COHORT_INSTANCE – declare an instance of a cohort type"
---

<p><code>CK_COHORT_INSTANCE</code> – declare an instance of a cohort type</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_COHORT_INSTANCE(COHORT_NAME cohort_name);</code></pre><h2>DESCRIPTION</h2>
<p>The user must use this macro to declare instances of cohort types that they have defined. For instance, if they have used the CK_COHORT_PROTOTYPE macro to define a cohort type with name foo, they would create an instance of this type as follows: <br/> CK_COHORT_INSTANCE(foo) cohort;</p>
<p>This macro should also be used when allocating memory for cohorts. For instance, to allocate a block of 4 cohorts: <br/> CK_COHORT_INSTANCE(foo) *cohorts = malloc(4 * sizeof(CK_COHORT_INSTANCE(foo)));</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_cohort/">ck_cohort</a>(3), <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_instance/">CK_COHORT_INSTANCE</a>(3), CK_COHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_cohort_lock/">CK_COHORT_LOCK</a>(3), <a href="/docs/linux/man/3-ck_cohort_unlock/">CK_COHORT_UNLOCK</a>(3), CK_COHORT_LOCKED(3), <a href="/docs/linux/man/3-ck_cohort_trylock/">CK_COHORT_TRYLOCK</a>(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
