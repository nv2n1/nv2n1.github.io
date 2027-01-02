---
title: "rc_buildreq(3)"
name: "rc_buildreq"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rc_buildreq/"
description: "rc_buildreq –"
---

<p>rc_buildreq –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;radcli/radcli.h&gt;
void rc_buildreq(
    rc_handle const  *rh,
    SEND_DATA        *data,
    int               code,
    char             *server,
    unsigned short    port,
    char             *secret,
    int               timeout,
    int               retries
);</code></pre><h2>DESCRIPTION</h2>
<p>Build a skeleton RADIUS request using information from the config file</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>rh</b></dt> 
<dd>a handle to parsed configuration.  </dd> 
<dt><b>data</b></dt> 
<dd>a pointer to a SEND_DATA structure.  </dd> 
<dt><b>code</b></dt> 
<dd>one of standard RADIUS codes (e.g., PW_ACCESS_REQUEST).  </dd> 
<dt><b>server</b></dt> 
<dd>the name of the server.  </dd> 
<dt><b>port</b></dt> 
<dd>the server's port number.  </dd> 
<dt><b>secret</b></dt> 
<dd>the secret used by the server.  </dd> 
<dt><b>timeout</b></dt> 
<dd>the timeout in seconds of a message.  </dd> 
<dt><b>retries</b></dt> 
<dd>the number of retries.  </dd>
</dl> <h2>STRUCTURES</h2> <h3></h3>
 <pre><b></b>
<b>struct send_data {</b>
<b>  uint8_t      </b><i>code</i><b>;          // RADIUS packet code. </b>
<b>  uint8_t      </b><i>seq_nbr</i><b>;       // Packet sequence number. </b>
<b>  char        *</b><i>server</i><b>;        // Name/addrress of RADIUS server. </b>
<b>  int          </b><i>svc_port</i><b>;      // RADIUS protocol destination port. </b>
<b>  char        *</b><i>secret</i><b>;        // Shared secret of RADIUS server. </b>
<b>  int          </b><i>timeout</i><b>;       // Session timeout in seconds. </b>
<b>  int          </b><i>retries</i><b>;</b>
<b>  VALUE_PAIR  *</b><i>send_pairs</i><b>;    // More a/v pairs to send. </b>
<b>  VALUE_PAIR  *</b><i>receive_pairs</i><b>; // Where to place received a/v pairs. </b>
<b>};</b>
<b></b><i></i></pre> <h2>SEE ALSO</h2>
<p><i>radcli.h</i>(3), <i>rc_aaa</i>(3), <i>rc_aaa_ctx</i>(3), <i>rc_aaa_ctx_free</i>(3), <i>rc_aaa_ctx_get_secret</i>(3), <i>rc_aaa_ctx_get_vector</i>(3), <i>rc_aaa_ctx_server</i>(3), <i>rc_acct</i>(3), <i>rc_acct_proxy</i>(3), <i>rc_add_config</i>(3), <i>rc_apply_config</i>(3), <i>rc_auth</i>(3), <i>rc_auth_proxy</i>(3), <i>rc_avpair_add</i>(3), <i>rc_avpair_assign</i>(3), <i>rc_avpair_copy</i>(3), <i>rc_avpair_free</i>(3), <i>rc_avpair_gen</i>(3), <i>rc_avpair_get</i>(3), <i>rc_avpair_get_attr</i>(3), <i>rc_avpair_get_in6</i>(3), <i>rc_avpair_get_raw</i>(3), <i>rc_avpair_get_uint32</i>(3), <i>rc_avpair_insert</i>(3), <i>rc_avpair_log</i>(3), <i>rc_avpair_new</i>(3), <i>rc_avpair_next</i>(3), <i>rc_avpair_parse</i>(3), <i>rc_avpair_remove</i>(3), <i>rc_avpair_tostr</i>(3), <i>rc_buildreq</i>(3), <i>rc_check</i>(3), <i>rc_check_tls</i>(3), <i>rc_conf_int</i>(3), <i>rc_conf_srv</i>(3), <i>rc_conf_str</i>(3), <i>rc_config_free</i>(3), <i>rc_config_init</i>(3), <i>rc_destroy</i>(3), <i>rc_dict_findattr</i>(3), <i>rc_dict_findval</i>(3), <i>rc_dict_findvend</i>(3), <i>rc_dict_free</i>(3), <i>rc_dict_getattr</i>(3), <i>rc_dict_getval</i>(3), <i>rc_dict_getvend</i>(3), <i>rc_find_server_addr</i>(3), <i>rc_get_socket_type</i>(3), <i>rc_get_srcaddr</i>(3), <i>rc_getport</i>(3), <i>rc_mksid</i>(3), <i>rc_new</i>(3), <i>rc_openlog</i>(3), <i>rc_own_hostname</i>(3), <i>rc_read_config</i>(3), <i>rc_read_dictionary</i>(3), <i>rc_read_dictionary_from_buffer</i>(3), <i>rc_send_server</i>(3), <i>rc_setdebug</i>(3), <i>rc_test_config</i>(3), <i>rc_tls_fd</i>(3)</p>
