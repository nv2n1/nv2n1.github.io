---
title: "qb_ipcs_response_send(3)"
name: "qb_ipcs_response_send"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_response_send/"
description: "qb_ipcs_response_send – Send a response to a incoming request."
---

<p>qb_ipcs_response_send – Send a response to a incoming request.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
ssize_t qb_ipcs_response_send(
    qb_ipcs_connection_t   *c,     /* connection instance */
    const void             *data,  /* the message to send */
    size_t                  size   /* the size of the message */
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>
<p><b>data </b><i>the message to send </i></p>
<p><b>size </b><i>the size of the message </i></p>  <h2>RETURN VALUE</h2>
<p>size sent or -errno for errors</p> <h2>NOTE</h2>
<p>the data must include a <i>qb_ipc_response_header</i> at the top of the message. The client will read the size field to determine how much to recv.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
