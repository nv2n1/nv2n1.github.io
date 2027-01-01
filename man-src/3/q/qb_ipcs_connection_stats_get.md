---
title: "qb_ipcs_connection_stats_get(3)"
name: "qb_ipcs_connection_stats_get"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_connection_stats_get/"
description: "qb_ipcs_connection_stats_get – Get the connection statistics."
---

<p>qb_ipcs_connection_stats_get – Get the connection statistics.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
int32_t qb_ipcs_connection_stats_get(
    qb_ipcs_connection_t              *c,                 /* connection instance */
    struct qb_ipcs_connection_stats   *stats,             /* (out) the statistics structure */
    int32_t                            clear_after_read   /* clear stats after copying them into stats */
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>
<p><b>stats </b><i>(out) the statistics structure </i></p>
<p><b>clear_after_read </b><i>clear stats after copying them into stats </i></p>  <h2>STRUCTURES</h2>
<pre><b></b>
<b>struct qb_ipcs_connection_stats {</b>
<b></b>
<b></b>
<b>    </b><b>int32_t   </b><b></b><i>client_pid</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint64_t  </b><b></b><i>requests</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint64_t  </b><b></b><i>responses</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint64_t  </b><b></b><i>events</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint64_t  </b><b></b><i>send_retries</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint64_t  </b><b></b><i>recv_retries</i><b>;</b>
<b></b><b></b>
<b>    </b><b>int32_t   </b><b></b><i>flow_control_state</i><b>;</b>
<b></b><b></b>
<b>    </b><b>uint64_t  </b><b></b><i>flow_control_count</i><b>;</b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>0 == ok; -errno to indicate a failure</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_event_sendv</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
