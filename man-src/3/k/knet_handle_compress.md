---
title: "knet_handle_compress(3)"
name: "knet_handle_compress"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_handle_compress/"
description: "knet_handle_compress – Set up packet compression."
---

<p>knet_handle_compress – Set up packet compression.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_handle_compress(
    knet_handle_t                      knet_h,
    struct knet_handle_compress_cfg   *knet_handle_compress_cfg
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_handle_compress</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>knet_handle_compress_cfg - pointer to a knet_handle_compress_cfg structure</p>
<p>compress_model contains the model name. See &quot;compress_level&quot; for the list of accepted values. Setting the value to &quot;none&quot; disables compression.</p>
<p>compress_threshold tells the transmission thread to NOT compress any packets that are smaller than the value indicated. Default 100 bytes. Set to 0 to reset to the default. Set to 1 to compress everything. Max accepted value is KNET_MAX_PACKET_SIZE.</p>
<p>compress_level is the &quot;level&quot; parameter for most models: zlib: 0 (no compression), 1 (minimal) .. 9 (max compression). lz4: 1 (max compression)... 9 (fastest compression). lz4hc: 1 (min compression) ... LZ4HC_MAX_CLEVEL (16) or LZ4HC_CLEVEL_MAX (12) depending on the version of lz4hc libknet was built with. lzma: 0 (minimal) .. 9 (max compression) bzip2: 1 (minimal) .. 9 (max compression) For lzo2 it selects the algorithm to use: 1 : lzo1x_1_compress (default) 11 : lzo1x_1_11_compress 12 : lzo1x_1_12_compress 15 : lzo1x_1_15_compress 999: lzo1x_999_compress Other values select the default algorithm. Please refer to the documentation of the respective compression library for guidance about setting this value.</p>
<p>Implementation notes:it is possible to enable/disable compression at any time.</p>
<p>nodes can be using a different compression algorithm at any time.</p>
<p>knet does NOT implement the compression algorithm directly. it relies on external libraries for this functionality. Please read the libraries man pages to figure out which algorithm/compression level is best for the data you are planning to transmit.</p> <h2>STRUCTURES</h2>
<pre>Structure passed into knet_handle_compress() to tell knet what type of compression to use for this communiction 
<b></b>
<b>struct knet_handle_compress_cfg {</b>
<b></b>
<b></b>
<b>    </b><b>char      </b><b></b><i>compress_model[16]</i><b>;</b>  /* Compression library to use, bzip2 etc... */
<b></b>
<b></b>    /*
     * Threshold. Packets smaller than this will not be compressed
     */
    <b>uint32_t  </b><i>compress_threshold</i>;
<b></b>
<b></b>    /*
     * Passed into the compression library as an indication of the level of
     * compression to apply
     */
    <b>int       </b><i>compress_level</i>;
};
<i></i></pre> <h2>RETURN VALUE</h2>
<p>knet_handle_compress returns 0 on success -1 on error and errno is set. EINVAL means that either the model or the level are not supported.</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_link_get_status</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_handle_crypto</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
