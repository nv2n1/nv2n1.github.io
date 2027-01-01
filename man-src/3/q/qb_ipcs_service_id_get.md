---
title: "qb_ipcs_service_id_get(3)"
name: "qb_ipcs_service_id_get"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_service_id_get/"
description: "qb_ipcs_service_id_get – Get the service id related to this connection's service."
---

<p>qb_ipcs_service_id_get – Get the service id related to this connection's service.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
int32_t qb_ipcs_service_id_get(
    qb_ipcs_connection_t   *c
);</code></pre><h2>DESCRIPTION</h2>
<p>(as passed into <i>qb_ipcs_create()</i></p> <h2>RETURN VALUE</h2>
<p>service id.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
