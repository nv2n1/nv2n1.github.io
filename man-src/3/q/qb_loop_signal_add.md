---
title: "qb_loop_signal_add(3)"
name: "qb_loop_signal_add"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_loop_signal_add/"
description: "qb_loop_signal_add – Add a signal job."
---

<p>qb_loop_signal_add – Add a signal job.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbloop.h&gt;
int32_t qb_loop_signal_add(
    qb_loop_t                  *l,            /* pointer to the loop instance */
    enum qb_loop_priority       p,            /* the priority */
    int32_t                     sig,          /* (SIGHUP or SIGINT) etc .... */
    void                       *data,         /* user data passed into the dispatch function */
    qb_loop_signal_dispatch_fn  dispatch_fn,  /* callback function */
    qb_loop_signal_handle      *handle        /* (out) a reference to the signal job */
);</code></pre><h2>PARAMS</h2>
<p><b>l </b><i>pointer to the loop instance </i></p>
<p><b>p </b><i>the priority </i></p>
<p><b>sig </b><i>(SIGHUP or SIGINT) etc .... </i></p>
<p><b>data </b><i>user data passed into the dispatch function </i></p>
<p><b>dispatch_fn </b><i>callback function </i></p>
<p><b>handle </b><i>(out) a reference to the signal job </i></p> <h2>DESCRIPTION</h2>
<p>Get a callback on this signal (not in the context of the signal).</p> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum qb_loop_priority {</b>
<b></b>
<b></b>
<b>    </b><b>  </b><b></b><i>QB_LOOP_LOW</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOOP_MED</i><b>;</b>
<b></b><b></b>
<b>    </b><b>  </b><b></b><i>QB_LOOP_HIGH</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>status (0 == ok, -errno == failure)</p> <h2>SEE ALSO</h2>
<p><i>qb_loop_job_del</i>(3), <i>qb_loop_run</i>(3), <i>qb_loop_create</i>(3), <i>qb_loop_stop</i>(3), <i>qb_loop_poll_low_fds_event_set</i>(3), <i>qb_loop_signal_del</i>(3), <i>qb_loop_job_add</i>(3), <i>qb_loop_poll_del</i>(3), <i>qb_loop_destroy</i>(3), <i>qb_loop_timer_expire_time_remaining</i>(3), <i>qb_loop_poll_mod</i>(3), <i>qb_loop_signal_mod</i>(3), <i>qb_loop_timer_del</i>(3), <i>qb_loop_timer_add</i>(3), <i>qb_loop_timer_is_running</i>(3), <i>qb_loop_timer_expire_time_get</i>(3), <i>qb_loop_poll_add</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
