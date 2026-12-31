---
title: "ck_rwcohort_read_lock(3)"
name: "ck_rwcohort_read_lock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rwcohort_read_lock/"
description: "CK_RWCOHORT_READ_LOCK – acquire read-only permission for cohort-based reader-writer lock"
---

<p><code>CK_RWCOHORT_READ_LOCK</code> – acquire read-only permission for cohort-based reader-writer lock</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_RWCOHORT_NEUTRAL_READ_LOCK(COHORT_NAME cohort_name, LOCK *lock, COHORT *cohort"void *global_context, void *local_context);
CK_RWCOHORT_RP_READ_LOCK(COHORT_NAME cohort_name, LOCK *lock, COHORT *cohort"void *global_context, void *local_context);
CK_RWCOHORT_WP_READ_LOCK(COHORT_NAME cohort_name, LOCK *lock, COHORT *cohort"void *global_context, void *local_context);</code></pre><h2>DESCRIPTION</h2>
<p>This call will acquire read-only permission from <var>lock</var>. The call will block until this permission has been acquired. <var>cohort</var> must point to a cohort whose global lock is the same as all other cohorts used with <var>lock</var>. The <var>global_context</var> and <var>local_context</var> arguments will be passed along as the context arguments to any calls to <var>cohort</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_cohort/">ck_cohort</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_prototype/">CK_RWCOHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_instance/">CK_RWCOHORT_INSTANCE</a>(3), CK_RWCOHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_rwcohort_init/">CK_RWCOHORT_INIT</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_read_unlock/">CK_RWCOHORT_READ_UNLOCK</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_write_lock/">CK_RWCOHORT_WRITE_LOCK</a>(3), <a href="/docs/linux/man/3-ck_rwcohort_write_unlock/">CK_RWCOHORT_WRITE_UNLOCK</a>(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
