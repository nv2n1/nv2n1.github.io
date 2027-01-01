---
title: "qb_util_stopwatch_split(3)"
name: "qb_util_stopwatch_split"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_util_stopwatch_split/"
description: "qb_util_stopwatch_split – Create a new time split (or lap time)"
---

<p>qb_util_stopwatch_split – Create a new time split (or lap time)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbutil.h&gt;
uint64_t qb_util_stopwatch_split(
    qb_util_stopwatch_t   *sw   /* the stopwatch */
);</code></pre><h2>PARAMS</h2>
<p><b>sw </b><i>the stopwatch </i></p>  <h2>RETURN VALUE</h2>
<p><b>the </b>relative split time in micro seconds</p>
<p><b>0 </b>if no more splits available</p> <h2>SEE ALSO</h2>
<p><i>qb_util_nano_current_get</i>(3), <i>qb_util_stopwatch_stop</i>(3), <i>qb_util_stopwatch_split_ctl</i>(3), <i>qb_thread_unlock</i>(3), <i>qb_strerror_r</i>(3), <i>qb_util_stopwatch_time_split_get</i>(3), <i>qb_util_set_log_function</i>(3), <i>qb_util_timespec_from_epoch_get</i>(3), <i>qb_thread_lock_destroy</i>(3), <i>qb_thread_trylock</i>(3), <i>qb_util_nano_monotonic_hz</i>(3), <i>qb_util_nano_from_epoch_get</i>(3), <i>qb_util_stopwatch_create</i>(3), <i>qb_util_stopwatch_split_last</i>(3), <i>qb_thread_lock</i>(3), <i>qb_util_stopwatch_free</i>(3), <i>qb_thread_lock_create</i>(3), <i>qb_timespec_add_ms</i>(3), <i>qb_util_stopwatch_start</i>(3), <i>qb_util_stopwatch_us_elapsed_get</i>(3), <i>qb_util_stopwatch_sec_elapsed_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
