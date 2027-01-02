---
title: "rc_aaa_ctx_server(3)"
name: "rc_aaa_ctx_server"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rc_aaa_ctx_server/"
description: "rc_aaa_ctx_server –"
---

<p>rc_aaa_ctx_server –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;radcli/radcli.h&gt;
int rc_aaa_ctx_server(
    rc_handle        *rh,
    RC_AAA_CTX      **ctx,
    SERVER           *aaaserver,
    rc_type           type,
    uint32_t          client_port,
    VALUE_PAIR       *send,
    VALUE_PAIR      **received,
    char             *msg,
    int               add_nas_port,
    rc_standard_codes request_type
);</code></pre><h2>DESCRIPTION</h2>
<p>Builds an authentication/accounting request for port id client_port with the value_pairs send and submits it to a specified server. This function keeps its state in ctx after a successful operation. It can be deallocated using rc_aaa_ctx_free().</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>rh</b></dt> 
<dd>a handle to parsed configuration.  </dd> 
<dt><b>ctx</b></dt> 
<dd>if non-NULL it will contain the context of the request; Its initial value should be NULL and it must be released using rc_aaa_ctx_free().  </dd> 
<dt><b>aaaserver</b></dt> 
<dd>a non-NULL SERVER to send the message to.  </dd> 
<dt><b>type</b></dt> 
 
<dt><b>client_port</b></dt> 
<dd>the client port number to use (may be zero to use any available).  </dd> 
<dt><b>send</b></dt> 
<dd>a VALUE_PAIR array of values (e.g., PW_USER_NAME).  </dd> 
<dt><b>received</b></dt> 
<dd>an allocated array of received values.  </dd> 
<dt><b>msg</b></dt> 
<dd>must be an array of PW_MAX_MSG_SIZE or NULL; will contain the concatenation of any PW_REPLY_MESSAGE received.  </dd> 
<dt><b>add_nas_port</b></dt> 
<dd>if non-zero it will include PW_NAS_PORT in sent pairs.  </dd> 
<dt><b>request_type</b></dt> 
<dd>one of standard RADIUS codes (e.g., PW_ACCESS_REQUEST).  </dd>
</dl> <h2>STRUCTURES</h2> <h3></h3>
<p>this structure directly, it is included for backwards compatibility only. Several of its fields have been deprecated.</p>
 <pre><b></b>
<b>struct server {</b>
<b>  int      </b><i>max</i><b>;</b>
<b>  char    *</b><i>name</i><b>;</b>
<b>  uint16_t </b><i>port</i><b>;</b>
<b>  char    *</b><i>secret</i><b>;</b>
<b>  double   </b><i>deadtime_ends</i><b>; // unused </b>
<b>};</b>
<b></b><i></i></pre> <h3></h3>
<p>this structure directly. Use the rc_avpair_get_ functions.</p>
 <pre><b></b>
<b>struct rc_value_pair {</b>
<b>  char                   </b><i>name</i><b>;      // attribute name if known. </b>
<b>  unsigned               </b><i>attribute</i><b>; // attribute numeric value of type rc_attr_id. </b>
<b>  rc_attr_type           </b><i>type</i><b>;      // attribute type. </b>
<b>  uint32_t               </b><i>lvalue</i><b>;    // attribute value if type is PW_TYPE_INTEGER, PW_TYPE_DATE or PW_TYPE_IPADDR. </b>
<b>  char                   </b><i>strvalue</i><b>;  // contains attribute value in other cases. </b>
<b>  struct rc_value_pair  *</b><i>next</i><b>;</b>
<b>  char                   </b><i>pad</i><b>;       // unused pad </b>
<b>};</b>
<b></b><i></i></pre> <h3></h3>
<p>this structure directly. Use the rc_avpair_get_ functions.</p>
 <pre><b></b>
<b>struct rc_value_pair {</b>
<b>  char                   </b><i>name</i><b>;      // attribute name if known. </b>
<b>  unsigned               </b><i>attribute</i><b>; // attribute numeric value of type rc_attr_id. </b>
<b>  rc_attr_type           </b><i>type</i><b>;      // attribute type. </b>
<b>  uint32_t               </b><i>lvalue</i><b>;    // attribute value if type is PW_TYPE_INTEGER, PW_TYPE_DATE or PW_TYPE_IPADDR. </b>
<b>  char                   </b><i>strvalue</i><b>;  // contains attribute value in other cases. </b>
<b>  struct rc_value_pair  *</b><i>next</i><b>;</b>
<b>  char                   </b><i>pad</i><b>;       // unused pad </b>
<b>};</b>
<b></b><i></i></pre> <h2>RETURN VALUE</h2>
<p>received value_pairs in received, messages from the server in msg and OK_RC (0) on success, CHALLENGE_RC (3) on Access-Challenge received, negative on failure as return value.</p> <h2>SEE ALSO</h2>
<p><i>radcli.h</i>(3), <i>rc_aaa</i>(3), <i>rc_aaa_ctx</i>(3), <i>rc_aaa_ctx_free</i>(3), <i>rc_aaa_ctx_get_secret</i>(3), <i>rc_aaa_ctx_get_vector</i>(3), <i>rc_aaa_ctx_server</i>(3), <i>rc_acct</i>(3), <i>rc_acct_proxy</i>(3), <i>rc_add_config</i>(3), <i>rc_apply_config</i>(3), <i>rc_auth</i>(3), <i>rc_auth_proxy</i>(3), <i>rc_avpair_add</i>(3), <i>rc_avpair_assign</i>(3), <i>rc_avpair_copy</i>(3), <i>rc_avpair_free</i>(3), <i>rc_avpair_gen</i>(3), <i>rc_avpair_get</i>(3), <i>rc_avpair_get_attr</i>(3), <i>rc_avpair_get_in6</i>(3), <i>rc_avpair_get_raw</i>(3), <i>rc_avpair_get_uint32</i>(3), <i>rc_avpair_insert</i>(3), <i>rc_avpair_log</i>(3), <i>rc_avpair_new</i>(3), <i>rc_avpair_next</i>(3), <i>rc_avpair_parse</i>(3), <i>rc_avpair_remove</i>(3), <i>rc_avpair_tostr</i>(3), <i>rc_buildreq</i>(3), <i>rc_check</i>(3), <i>rc_check_tls</i>(3), <i>rc_conf_int</i>(3), <i>rc_conf_srv</i>(3), <i>rc_conf_str</i>(3), <i>rc_config_free</i>(3), <i>rc_config_init</i>(3), <i>rc_destroy</i>(3), <i>rc_dict_findattr</i>(3), <i>rc_dict_findval</i>(3), <i>rc_dict_findvend</i>(3), <i>rc_dict_free</i>(3), <i>rc_dict_getattr</i>(3), <i>rc_dict_getval</i>(3), <i>rc_dict_getvend</i>(3), <i>rc_find_server_addr</i>(3), <i>rc_get_socket_type</i>(3), <i>rc_get_srcaddr</i>(3), <i>rc_getport</i>(3), <i>rc_mksid</i>(3), <i>rc_new</i>(3), <i>rc_openlog</i>(3), <i>rc_own_hostname</i>(3), <i>rc_read_config</i>(3), <i>rc_read_dictionary</i>(3), <i>rc_read_dictionary_from_buffer</i>(3), <i>rc_send_server</i>(3), <i>rc_setdebug</i>(3), <i>rc_test_config</i>(3), <i>rc_tls_fd</i>(3), <i>rc_aaa_ctx_free()</i></p>
