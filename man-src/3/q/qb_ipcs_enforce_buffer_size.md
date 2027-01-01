---
title: "qb_ipcs_enforce_buffer_size(3)"
name: "qb_ipcs_enforce_buffer_size"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_enforce_buffer_size/"
description: "qb_ipcs_enforce_buffer_size – Enforce the max buffer size clients must use from the server side."
---

<p>qb_ipcs_enforce_buffer_size – Enforce the max buffer size clients must use from the server side.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
void qb_ipcs_enforce_buffer_size(
    qb_ipcs_service_t   *s,             /* ipc server instance */
    uint32_t             max_buf_size   /* represented in bytes */
);</code></pre><h2>PARAMS</h2>
<p><b>s </b><i>ipc server instance </i></p>
<p><b>max_buf_size </b><i>represented in bytes </i></p>  <h2>NOTE</h2>
<p>Setting this will force client connections to use at least max_buf_size bytes as their buffer size. If this value is not set on the server, the clients enforce their own buffer sizes.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
