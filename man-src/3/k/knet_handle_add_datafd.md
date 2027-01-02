---
title: "knet_handle_add_datafd(3)"
name: "knet_handle_add_datafd"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_handle_add_datafd/"
description: "knet_handle_add_datafd – Install a file descriptor for communication."
---

<p>knet_handle_add_datafd – Install a file descriptor for communication.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_handle_add_datafd(
    knet_handle_t  knet_h,
    int           *datafd,
    int8_t        *channel
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_handle_add_datafd</p>
<p>IMPORTANT: In order to add datafd to knet, knet_handle_enable_sock_notify <b>MUST</b> be set and be able to handle both errors (-1) and 0 bytes read / write from the provided datafd. On read error (&lt; 0) from datafd, the socket is automatically removed from polling to avoid spinning on dead sockets. It is safe to call knet_handle_remove_datafd even on sockets that have been removed.</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>*datafd - read/write file descriptor. knet will read data here to send to the other hosts and will write data received from the network. Each data packet can be of max size KNET_MAX_PACKET_SIZE! Applications using knet_send/knet_recv will receive a proper error if the packet size is not within boundaries. Applications using their own functions to write to the datafd should NOT write more than KNET_MAX_PACKET_SIZE.</p>
<p>Please refer to handle.c on how to set up a socketpair.</p>
<p>datafd can be 0, and knet_handle_add_datafd will create a properly populated socket pair the same way as ping_test, or a value higher than 0. A negative number will return an error. On exit knet_handle_free will take care to cleanup the socketpair only if they have been created by knet_handle_add_datafd.</p>
<p>It is possible to pass either sockets or normal fds. User provided datafd will be marked as non-blocking and close-on-exec.</p>
<p>*channel - This value is analogous to the tag in VLAN tagging. A negative value will auto-allocate a channel. Setting a value between 0 and 31 will try to allocate that specific channel (unless already in use).</p>
<p>It is possible to add up to 32 datafds but be aware that each one of them must have a receiving end on the other host.</p>
<p>Example: hostA channel 0 will be delivered to datafd on hostB channel 0 hostA channel 1 to hostB channel 1.</p>
<p>Each channel must have a unique file descriptor.</p>
<p>If your application could have 2 channels on one host and one channel on another host, then you can use dst_host_filter to manipulate channel values on TX and RX.</p> <h2>RETURN VALUE</h2>
<p>knet_handle_add_datafd returns</p>
<p><b>0 </b>on success, *datafd will be populated with a socket if the original value was 0 or if a specific fd was set, the value is untouched. *channel will be populated with a channel number if the original value was negative or the value is untouched if a specific channel was requested.</p>
<p><b>-1 </b>on error and errno is set. *datafd and *channel are untouched or empty.</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_link_get_status</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
