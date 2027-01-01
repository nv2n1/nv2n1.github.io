---
title: "qb_ipcs_connection_auth_set(3)"
name: "qb_ipcs_connection_auth_set"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_connection_auth_set/"
description: "qb_ipcs_connection_auth_set – Set the permissions on and shared memory files so that both processes can read and write to them."
---

<p>qb_ipcs_connection_auth_set – Set the permissions on and shared memory files so that both processes can read and write to them.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
void qb_ipcs_connection_auth_set(
    qb_ipcs_connection_t   *conn,  /* connection instance */
    uid_t                   uid,   /* the user id to set. */
    gid_t                   gid,   /* the group id to set. */
    mode_t                  mode   /* the mode to set.*/
);</code></pre><h2>PARAMS</h2>
<p><b>conn </b><i>connection instance </i></p>
<p><b>uid </b><i>the user id to set. </i></p>
<p><b>gid </b><i>the group id to set. </i></p>
<p><b>mode </b><i>the mode to set.</i></p>  <h2>NOTE</h2>
<p>this must be called within the <i>qb_ipcs_connection_accept_fn()</i> callback.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
