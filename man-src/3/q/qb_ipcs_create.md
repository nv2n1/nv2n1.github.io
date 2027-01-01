---
title: "qb_ipcs_create(3)"
name: "qb_ipcs_create"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_create/"
description: "qb_ipcs_create – Create a new IPC server."
---

<p>qb_ipcs_create – Create a new IPC server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
qb_ipcs_service_t * qb_ipcs_create(
    const char                        *name,        /* for clients to connect to. */
    int32_t                            service_id,  /* an integer to associate with the service */
    enum qb_ipc_type                   type,        /* transport type. */
    struct qb_ipcs_service_handlers   *handlers     /* callbacks. */
);</code></pre><h2>PARAMS</h2>
<p><b>name </b><i>for clients to connect to. </i></p>
<p><b>service_id </b><i>an integer to associate with the service </i></p>
<p><b>type </b><i>transport type. </i></p>
<p><b>handlers </b><i>callbacks. </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_ipcs_service_handlers {</b>
<b></b>
<b></b>
<b>    </b><b>qb_ipcs_connection_accept_fn     </b><b></b><i>connection_accept</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_connection_created_fn    </b><b></b><i>connection_created</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_msg_process_fn           </b><b></b><i>msg_process</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_connection_closed_fn     </b><b></b><i>connection_closed</i><b>;</b>
<b></b><b></b>
<b>    </b><b>qb_ipcs_connection_destroyed_fn  </b><b></b><i>connection_destroyed</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>the new service instance.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
