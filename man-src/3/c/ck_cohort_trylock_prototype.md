---
title: "ck_cohort_trylock_prototype(3)"
name: "ck_cohort_trylock_prototype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_cohort_trylock_prototype/"
description: "CK_COHORT_TRYLOCK_PROTOTYPE – define cohort type with specified lock types"
---

<p><code>CK_COHORT_TRYLOCK_PROTOTYPE</code> – define cohort type with specified lock types</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_cohort.h&gt;
CK_COHORT_TRYLOCK_PROTOTYPE(COHORT_NAME cohort_name, LOCK_FXN global_lock_method, LOCK_FXN global_unlock_method, BOOL_LOCK_FXN global_locked_method, BOOL_LOCK_FXN global_trylock_method, LOCK_FXN local_lock_method, LOCK_FXN local_unlock_method, BOOL_LOCK_FXN local_locked_method, BOOL_LOCK_FXN local_trylock_method);</code></pre><h2>DESCRIPTION</h2>
<p>The ck_cohort.h header file does not define any cohort types. Instead, the user must use the CK_COHORT_PROTOTYPE or CK_COHORT_TRYLOCK_PROTOTYPE macros to define any types they want to use. They must use CK_COHORT_TRYLOCK_PROTOTYPE if they want their cohort type to have support for trylock operations. The CK_COHORT_TRYLOCK_PROTOTYPE macro takes the following arguments:</p>
<p><var>cohort_name</var> : An identifier used for this cohort type. This will have to be passed to each of the other CK_COHORT macros. <br/> <var>global_lock_method</var> : The method that should be called to acquire the global lock <br/> <var>global_unlock_method</var> : The method that should be called to relinquish the global lock <br/> <var>global_locked_method</var> : This method should return true iff the global lock is acquired by a thread. <br/> <var>global_trylock_method</var> : The method that should be called to try to acquire the global lock. It should not block and return true iff the lock was successfully acquired. <br/> <var>local_lock_method</var> : The method that should be called to acquire the local lock <br/> <var>local_unlock_method</var> : The method that should be called to relinquish the local lock <br/> <var>global_locked_method</var> : This method should return true iff the global lock is acquired by a thread. <br/> <var>local_trylock_method</var> : The method that should be called to try to acquire the local lock. It should not block and return true iff the lock was successfully acquired.</p>
<p>Instances of the defined cohort type can be declared as: <br/> CK_COHORT_INSTANCE(cohort_name) cohort;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_cohort/">ck_cohort</a>(3), <a href="/docs/linux/man/3-ck_cohort_prototype/">CK_COHORT_PROTOTYPE</a>(3), <a href="/docs/linux/man/3-ck_cohort_instance/">CK_COHORT_INSTANCE</a>(3), CK_COHORT_INITIALIZER(3), <a href="/docs/linux/man/3-ck_cohort_init/">CK_COHORT_INIT</a>(3), <a href="/docs/linux/man/3-ck_cohort_lock/">CK_COHORT_LOCK</a>(3), <a href="/docs/linux/man/3-ck_cohort_unlock/">CK_COHORT_UNLOCK</a>(3), CK_COHORT_LOCKED(3), <a href="/docs/linux/man/3-ck_cohort_trylock/">CK_COHORT_TRYLOCK</a>(3),</p>
<p>Additional information available at http://concurrencykit.org/</p>
