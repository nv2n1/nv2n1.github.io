---
title: "qb_util_stopwatch_split_last(3)"
name: "qb_util_stopwatch_split_last"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_util_stopwatch_split_last/"
description: "qb_util_stopwatch_split_last – Get the last split index to be used by qb_util_stopwatch_time_split_get()"
---

<p>qb_util_stopwatch_split_last – Get the last split index to be used by <i>qb_util_stopwatch_time_split_get()</i></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbutil.h&gt;
uint32_t qb_util_stopwatch_split_last(
    qb_util_stopwatch_t   *sw   /* the stopwatch */
);</code></pre><h2>PARAMS</h2>
<p><b>sw </b><i>the stopwatch </i></p>  <h2>RETURN VALUE</h2>
<p>the last entry index</p> <h2>NOTE</h2>
<p>this is zero based</p> <h2>SEE ALSO</h2>
<p><i>qb_util_nano_current_get</i>(3), <i>qb_util_stopwatch_stop</i>(3), <i>qb_util_stopwatch_split</i>(3), <i>qb_util_stopwatch_split_ctl</i>(3), <i>qb_thread_unlock</i>(3), <i>qb_strerror_r</i>(3), <i>qb_util_stopwatch_time_split_get</i>(3), <i>qb_util_set_log_function</i>(3), <i>qb_util_timespec_from_epoch_get</i>(3), <i>qb_thread_lock_destroy</i>(3), <i>qb_thread_trylock</i>(3), <i>qb_util_nano_monotonic_hz</i>(3), <i>qb_util_nano_from_epoch_get</i>(3), <i>qb_util_stopwatch_create</i>(3), <i>qb_thread_lock</i>(3), <i>qb_util_stopwatch_free</i>(3), <i>qb_thread_lock_create</i>(3), <i>qb_timespec_add_ms</i>(3), <i>qb_util_stopwatch_start</i>(3), <i>qb_util_stopwatch_us_elapsed_get</i>(3), <i>qb_util_stopwatch_sec_elapsed_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
