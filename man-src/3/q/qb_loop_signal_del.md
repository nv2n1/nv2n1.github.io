---
title: "qb_loop_signal_del(3)"
name: "qb_loop_signal_del"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_loop_signal_del/"
description: "qb_loop_signal_del – Delete the signal job."
---

<p>qb_loop_signal_del – Delete the signal job.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbloop.h&gt;
int32_t qb_loop_signal_del(
    qb_loop_t             *l,       /* pointer to the loop instance */
    qb_loop_signal_handle  handle   /* (in) a reference to the signal job */
);</code></pre><h2>PARAMS</h2>
<p><b>l </b><i>pointer to the loop instance </i></p>
<p><b>handle </b><i>(in) a reference to the signal job </i></p>  <h2>RETURN VALUE</h2>
<p>status (0 == ok, -errno == failure)</p> <h2>SEE ALSO</h2>
<p><i>qb_loop_job_del</i>(3), <i>qb_loop_run</i>(3), <i>qb_loop_create</i>(3), <i>qb_loop_stop</i>(3), <i>qb_loop_poll_low_fds_event_set</i>(3), <i>qb_loop_signal_add</i>(3), <i>qb_loop_job_add</i>(3), <i>qb_loop_poll_del</i>(3), <i>qb_loop_destroy</i>(3), <i>qb_loop_timer_expire_time_remaining</i>(3), <i>qb_loop_poll_mod</i>(3), <i>qb_loop_signal_mod</i>(3), <i>qb_loop_timer_del</i>(3), <i>qb_loop_timer_add</i>(3), <i>qb_loop_timer_is_running</i>(3), <i>qb_loop_timer_expire_time_get</i>(3), <i>qb_loop_poll_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
