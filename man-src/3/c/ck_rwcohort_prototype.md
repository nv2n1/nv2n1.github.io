---
title: "ck_rwcohort_prototype(3)"
name: "ck_rwcohort_prototype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rwcohort_prototype/"
description: "CK_RWCOHORT_PROTOTYPE – define reader-writer cohort-based lock using the specified cohort type"
---

<p><code>CK_RWCOHORT_PROTOTYPE</code> – define reader-writer cohort-based lock using the specified cohort type</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rwcohort.h&gt;
CK_RWCOHORT_NEUTRAL_PROTOTYPE(COHORT_NAME cohort_name);
CK_RWCOHORT_RP_PROTOTYPE(COHORT_NAME cohort_name);
CK_RWCOHORT_WP_PROTOTYPE(COHORT_NAME cohort_name);</code></pre><h2>DESCRIPTION</h2>
<p>The ck_rwcohort.h header file does not define any cohort types. Instead, the user must use the CK_RWCOHORT_PROTOTYPE macro to define any types they want to use. This macro takes a single argument which corresponds to the type of the cohort lock that the reader-writer lock should use. A cohort type must have already been defined with that name using the <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3) or <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3) macros.</p>
<p>Instances of the defined lock type can be declared as: <br/> CK_RWCOHORT_INSTANCE(cohort_name) lock;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rwcohort/">ck_rwcohort</a>(3), <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_trylock_prototype/">CK_COHORT_TRYLOCK_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_instance/">CK_RWCOHORT_INSTANCE</a>(3), CK_RWCOHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_rwcohort_init/">CK_RWCOHORT_INIT</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_read_lock/">CK_RWCOHORT_READ_LOCK</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_read_unlock/">CK_RWCOHORT_READ_UNLOCK</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_write_lock/">CK_RWCOHORT_WRITE_LOCK</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_write_unlock/">CK_RWCOHORT_WRITE_UNLOCK</a>(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
