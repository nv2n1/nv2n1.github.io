---
title: "qb_thread_lock_create(3)"
name: "qb_thread_lock_create"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_thread_lock_create/"
description: "qb_thread_lock_create – Create a new lock of the given type."
---

<p>qb_thread_lock_create – Create a new lock of the given type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbutil.h&gt;
qb_thread_lock_t * qb_thread_lock_create(
    /*
     * QB_THREAD_LOCK_SHORT == spinlock (where available, else mutex)
     * QB_THREAD_LOCK_LONG == mutex
     */
    qb_thread_lock_type_t  type
);</code></pre><h2>PARAMS</h2>
<p><b>type </b><i>QB_THREAD_LOCK_SHORT == spinlock (where available, else mutex) QB_THREAD_LOCK_LONG == mutex </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum qb_thread_lock_type_t {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>QB_THREAD_LOCK_SHORT</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_THREAD_LOCK_LONG</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>pointer to qb_thread_lock_type_t or NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>qb_util_nano_current_get</i>(3), <i>qb_util_stopwatch_stop</i>(3), <i>qb_util_stopwatch_split</i>(3), <i>qb_util_stopwatch_split_ctl</i>(3), <i>qb_thread_unlock</i>(3), <i>qb_strerror_r</i>(3), <i>qb_util_stopwatch_time_split_get</i>(3), <i>qb_util_set_log_function</i>(3), <i>qb_util_timespec_from_epoch_get</i>(3), <i>qb_thread_lock_destroy</i>(3), <i>qb_thread_trylock</i>(3), <i>qb_util_nano_monotonic_hz</i>(3), <i>qb_util_nano_from_epoch_get</i>(3), <i>qb_util_stopwatch_create</i>(3), <i>qb_util_stopwatch_split_last</i>(3), <i>qb_thread_lock</i>(3), <i>qb_util_stopwatch_free</i>(3), <i>qb_timespec_add_ms</i>(3), <i>qb_util_stopwatch_start</i>(3), <i>qb_util_stopwatch_us_elapsed_get</i>(3), <i>qb_util_stopwatch_sec_elapsed_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
