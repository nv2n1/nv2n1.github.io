---
title: "knet_handle_crypto(3)"
name: "knet_handle_crypto"
section: "3"
letter: "k"
url: "/docs/linux/man/3-knet_handle_crypto/"
description: "knet_handle_crypto – set up packet cryptographic signing & encryption"
---

<p>knet_handle_crypto – set up packet cryptographic signing &amp; encryption</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libknet.h&gt;
int knet_handle_crypto(
    knet_handle_t                    knet_h,
    struct knet_handle_crypto_cfg   *knet_handle_crypto_cfg
);</code></pre><h2>DESCRIPTION</h2>
<p>knet_handle_crypto</p>
<p>knet_h - pointer to knet_handle_t</p>
<p>knet_handle_crypto_cfg - pointer to a knet_handle_crypto_cfg structure see knet_handle_crypto_set_config(3) for details.</p>
<p>Implementation notes:</p>
<p>knet_handle_crypto(3) is now a wrapper for knet_handle_crypto_set_config(3) and knet_handle_crypto_use_config(3) with config_num set to 1.</p> <h2>STRUCTURES</h2>
<pre>Structure passed into knet_handle_set_crypto_config() to determine the crypto options to use for the current communications handle 
<b></b>
<b>struct knet_handle_crypto_cfg {</b>
<b></b>
<b></b>
<b>    </b><b>char           </b><b></b><i>crypto_model[16]</i><b>;</b>               /* Model to use. nss, openssl, etc */
<b></b>
<b>    </b><b>char           </b><b></b><i>crypto_cipher_type[16]</i><b>;</b>         /* Cipher type name for encryption. aes 256 etc */
<b></b>
<b>    </b><b>char           </b><b></b><i>crypto_hash_type[16]</i><b>;</b>           /* Hash type for digest. sha512 etc */
<b></b>
<b>    </b><b>unsigned char  </b><b></b><i>private_key[KNET_MAX_KEY_LEN]</i><b>;</b>  /* Private key */
<b></b>
<b>    </b><b>unsigned int   </b><b></b><i>private_key_len</i><b>;</b>                /* Length of private key */
};
<b></b></pre> <h2>RETURN VALUE</h2>
<p>knet_handle_crypto returns:</p>
<p><b>0 </b>on success</p>
<p><b>-1 </b>on error and errno is set.</p>
<p><b>-2 </b>on crypto subsystem initialization error. No errno is provided at the moment (yet).</p> <h2>SEE ALSO</h2>
<p><i>knet_handle_remove_datafd</i>(3), <i>knet_handle_get_stats</i>(3), <i>knet_host_add</i>(3), <i>knet_handle_pmtud_setfreq</i>(3), <i>knet_handle_pmtud_get</i>(3), <i>knet_handle_crypto_use_config</i>(3), <i>knet_host_get_id_by_host_name</i>(3), <i>knet_host_get_status</i>(3), <i>knet_link_add_acl</i>(3), <i>knet_link_get_pong_count</i>(3), <i>knet_link_get_priority</i>(3), <i>knet_handle_free</i>(3), <i>knet_handle_enable_sock_notify</i>(3), <i>knet_handle_get_datafd</i>(3), <i>knet_recv</i>(3), <i>knet_link_get_ping_timers</i>(3), <i>knet_log_get_subsystem_id</i>(3), <i>knet_host_remove</i>(3), <i>knet_host_enable_status_change_notify</i>(3), <i>knet_strtoaddr</i>(3), <i>knet_link_rm_acl</i>(3), <i>knet_send</i>(3), <i>knet_handle_enable_pmtud_notify</i>(3), <i>knet_handle_get_transport_reconnect_interval</i>(3), <i>knet_link_get_enable</i>(3), <i>knet_link_set_priority</i>(3), <i>knet_log_set_loglevel</i>(3), <i>knet_handle_get_channel</i>(3), <i>knet_link_get_config</i>(3), <i>knet_link_get_link_list</i>(3), <i>knet_get_transport_list</i>(3), <i>knet_get_transport_id_by_name</i>(3), <i>knet_log_get_loglevel_id</i>(3), <i>knet_handle_new_ex</i>(3), <i>knet_host_set_name</i>(3), <i>knet_addrtostr</i>(3), <i>knet_handle_setfwd</i>(3), <i>knet_get_compress_list</i>(3), <i>knet_host_set_policy</i>(3), <i>knet_get_transport_name_by_id</i>(3), <i>knet_handle_enable_filter</i>(3), <i>knet_handle_crypto_rx_clear_traffic</i>(3), <i>knet_handle_compress</i>(3), <i>knet_link_get_status</i>(3), <i>knet_handle_add_datafd</i>(3), <i>knet_send_sync</i>(3), <i>knet_log_get_loglevel_name</i>(3), <i>knet_handle_enable_access_lists</i>(3), <i>knet_host_get_host_list</i>(3), <i>knet_host_get_policy</i>(3), <i>knet_link_set_enable</i>(3), <i>knet_link_set_pong_count</i>(3), <i>knet_log_get_subsystem_name</i>(3), <i>knet_host_get_name_by_host_id</i>(3), <i>knet_link_clear_config</i>(3), <i>knet_log_get_loglevel</i>(3), <i>knet_handle_new</i>(3), <i>knet_handle_pmtud_getfreq</i>(3), <i>knet_handle_pmtud_set</i>(3), <i>knet_handle_clear_stats</i>(3), <i>knet_link_set_config</i>(3), <i>knet_handle_crypto_set_config</i>(3), <i>knet_get_crypto_list</i>(3), <i>knet_handle_set_transport_reconnect_interval</i>(3), <i>knet_link_clear_acl</i>(3), <i>knet_link_set_ping_timers</i>(3), <i>knet_handle_setprio_dscp</i>(3), <i>knet_link_insert_acl</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Red Hat, Inc. All rights reserved.</p>
