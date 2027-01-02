---
title: "knet_get_transport_list(3)"
name: "knet_get_transport_list"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_get_transport_list/"
description: "knet_get_transport_list – Get a list of the transports support by this build of knet."
---

<p>knet_get_transport_list – Get a list of the transports support by this build of knet.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_get_transport_list(
    struct knet_transport_info   *transport_list,
    size_t                       *transport_list_entries
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_get_transport_list</p>
<p>transport_list - an array of struct transport_info that must be at least of size struct transport_info * KNET_MAX_TRANSPORTS</p>
<p>transport_list_entries - pointer to a size_t where to store how many transports are available in this build of libknet.</p> <h2>STRUCTURES</h2>
<pre>Transport information returned from knet_get_transport_list() 
<b></b>
<b>struct knet_transport_info {</b>
<b></b>
<b></b>
<b>    </b><b>const char   *</b><b></b><i>name</i><b>;</b>        /* Transport name. UDP, SCTP, etc... */
<b></b>
<b>    </b><b>uint8_t       </b><b></b><i>id</i><b>;</b>          /* value that can be used for knet_link_set_config() */
<b></b>
<b>    </b><b>uint8_t       </b><b></b><i>properties</i><b>;</b>  /* currently unused */
<b></b>
<b>    </b><b>char          </b><b></b><i>pad[256]</i><b>;</b>    /* currently unused */
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>knet_get_transport_list returns 0 on success -1 on error and errno is set.</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_link_get_status</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
