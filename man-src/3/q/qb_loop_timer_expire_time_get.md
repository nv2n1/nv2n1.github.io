---
title: "qb_loop_timer_expire_time_get(3)"
name: "qb_loop_timer_expire_time_get"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_loop_timer_expire_time_get/"
description: "qb_loop_timer_expire_time_get – Get the expiration time of the timer, as set when the timer was created."
---

<p>qb_loop_timer_expire_time_get – Get the expiration time of the timer, as set when the timer was created.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbloop.h&gt;
uint64_t qb_loop_timer_expire_time_get(
    struct qb_loop       *l,   /* pointer to the loop instance */
    qb_loop_timer_handle  th   /* timer handle. */
);</code></pre><h2>PARAMS</h2>
<p><b>l </b><i>pointer to the loop instance </i></p>
<p><b>th </b><i>timer handle. </i></p>  <h2>RETURN VALUE</h2>
<p>nano seconds at which the timer will expire</p> <h2>NOTE</h2>
<p>if the timer has already expired it will return 0</p> <h2>SEE ALSO</h2>
<p><i>qb_loop_job_del</i>(3), <i>qb_loop_run</i>(3), <i>qb_loop_create</i>(3), <i>qb_loop_stop</i>(3), <i>qb_loop_poll_low_fds_event_set</i>(3), <i>qb_loop_signal_del</i>(3), <i>qb_loop_signal_add</i>(3), <i>qb_loop_job_add</i>(3), <i>qb_loop_poll_del</i>(3), <i>qb_loop_destroy</i>(3), <i>qb_loop_timer_expire_time_remaining</i>(3), <i>qb_loop_poll_mod</i>(3), <i>qb_loop_signal_mod</i>(3), <i>qb_loop_timer_del</i>(3), <i>qb_loop_timer_add</i>(3), <i>qb_loop_timer_is_running</i>(3), <i>qb_loop_poll_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
