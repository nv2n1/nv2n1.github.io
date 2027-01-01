---
title: "qb_ipcs_poll_handlers_set(3)"
name: "qb_ipcs_poll_handlers_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_poll_handlers_set/"
description: "qb_ipcs_poll_handlers_set – Set your poll callbacks."
---

<p>qb_ipcs_poll_handlers_set – Set your poll callbacks.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
void qb_ipcs_poll_handlers_set(
    qb_ipcs_service_t              *s,         /* service instance */
    struct qb_ipcs_poll_handlers   *handlers   /* the handlers that you want ipcs to use. */
);</code></pre><h2>PARAMS</h2>
<p><b>s </b><i>service instance </i></p>
<p><b>handlers </b><i>the handlers that you want ipcs to use. </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_ipcs_poll_handlers {</b>
<b></b>
<b></b>
<b>    </b><b>qb_ipcs_job_add_fn       </b><b></b><i>job_add</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_dispatch_add_fn  </b><b></b><i>dispatch_add</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_dispatch_mod_fn  </b><b></b><i>dispatch_mod</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_dispatch_del_fn  </b><b></b><i>dispatch_del</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
