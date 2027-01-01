---
title: "qb_ipcs_connection_get_buffer_size(3)"
name: "qb_ipcs_connection_get_buffer_size"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_connection_get_buffer_size/"
description: "qb_ipcs_connection_get_buffer_size – Retrieve the connection ipc buffer size."
---

<p>qb_ipcs_connection_get_buffer_size – Retrieve the connection ipc buffer size.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
int32_t qb_ipcs_connection_get_buffer_size(
    qb_ipcs_connection_t   *conn   /* connection instance */
);</code></pre><h2>PARAMS</h2>
<p><b>conn </b><i>connection instance </i></p> <h2>DESCRIPTION</h2>
<p>This reflects the largest size msg that can be sent or received.</p> <h2>RETURN VALUE</h2>
<p>msg size in bytes, negative value on error.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
