---
title: "coap_new_client_session_oscore_psk(3)"
name: "coap_new_client_session_oscore_psk"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_new_client_session_oscore_psk/"
description: "coap_new_client_session_oscore_psk – Work with CoAP OSCORE"
---

<p>coap_oscore, coap_new_oscore_conf, coap_delete_oscore_conf, coap_new_oscore_recipient, coap_delete_oscore_recipient, coap_new_client_session_oscore, coap_new_client_session_oscore_pki, coap_new_client_session_oscore_psk, coap_context_oscore_server - Work with CoAP OSCORE</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_oscore_conf_t *coap_new_oscore_conf(coap_str_const_t conf_mem, coap_oscore_save_seq_num_t save_seq_num_func, void *save_seq_num_func_param, uint64_t start_seq_num);
int coap_delete_oscore_conf(coap_oscore_conf_t *oscore_conf);
int coap_new_oscore_recipient(coap_context_t *context, coap_bin_const_t *recipient_id);
int coap_delete_oscore_recipient(coap_context_t *context, coap_bin_const_t *recipient_id);
coap_session_t *coap_new_client_session_oscore(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto, coap_oscore_conf_t *oscore_conf);
coap_session_t *coap_new_client_session_oscore_psk(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto, coap_dtls_cpsk_t *psk_data, coap_oscore_conf_t *oscore_conf);
coap_session_t *coap_new_client_session_oscore_pki(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto, coap_dtls_pki_t *pki_data, coap_oscore_conf_t *oscore_conf);
int coap_context_oscore_server(coap_context_t *context, coap_oscore_conf_t *oscore_conf);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This describes libcoap’s support for using OSCORE as defined in RFC8613.</p>
<p>OSCORE provides end-to-end protection between endpoints communicating using CoAP. (D)TLS can only protect HOP by HOP traffic which allows proxies to manipulate information.</p> <h2>CALLBACK HANDLER</h2>
<p><b>Callback Type: coap_oscore_save_seq_num_t</b></p>
<p>The coap_oscore_save_seq_num_t method handler function prototype is defined as:</p>
 <pre>/**
 * Definition of the function used to save the current Sender Sequence Number
 *
 * @param sender_seq_num The Sender Sequence Number to save in non-volatile
 *                      memory.
 * @param param The save_seq_num_func_param provided to
 *              coap_new_oscore_context().
 *
 * @return @c 1 if success, else @c 0 if a failure of some sort.
 */
typedef int (*coap_oscore_save_seq_num_t)(uint64_t sender_seq_num, void *param);</pre> <h2>FUNCTIONS</h2>
<p><b>Function: coap_new_oscore_conf()</b></p>
<p>The <b>coap_new_oscore_conf</b>() function is used to build a new OSCORE configuration. It parses the provided OSCORE configuration in <i>conf_mem</i>. The format of the keywords, encoding types and values is documented in <b>coap-oscore-conf</b>(5). It also sets an optional function <i>save_seq_num_func</i> (which gets <i>save_seq_num_func_param</i> passed in) that is called to store the next Sender Sequence Number (SSN) in non-volatile storage. The latest next SSN from non-volatile storage (or 0) is then put in <i>start_seq_num</i>. SSN are used so that anti-replay mechanisms do not kick in following application restarts. The rate of calling <i>save_seq_num_func</i> can be controlled by the <i>ssn_freq</i> parameter as defined in <b>coap-oscore-conf</b>(5).</p>
<p>This OSCORE configuration is then used in the client and server OSCORE version of the setup functions.</p>
<p>If the server is proxy enabled and the new incoming session is OSCORE encoded with the Outer CoAP ProxyScheme and Host options set, then the libcoap logic will determine whether the server is the final endpoint of the session, or whether the proxy will be forwarding the session off to another server, based on how <b>coap_resource_proxy_uri_init</b>(3) configured the proxy logic. If the session is going to forwarded, then the OSCORE protection will not be removed.</p>
<p>If <b>coap_context_oscore_server</b>() is not called and the proxy logic (if set) indicates the session will get forwarded, then the OSCORE protection is untouched, otherwise the session will get dropped with an unknown critical option error response.</p>
<p><b>Function: coap_new_oscore_recipient()</b></p>
<p>The <b>coap_new_oscore_recipient</b>() is used to add a new <i>recipient_id</i> to the OSCORE information associated with <i>context</i>. The new <i>recipient_id</i> should be unique and this function should only be used for server based applications as the client will only ever use the first defined <i>recipient_id</i>. It is assumed that <b>coap_context_oscore_server</b>() has already been called to update <i>context</i> with the appropriate OSCORE information.</p>
<p><b>Function: coap_delete_oscore_recipient()</b></p>
<p>The <b>coap_delete_oscore_recipient</b>() is used to remove the <i>recipient_id</i> from the OSCORE information associated with <i>context</i>. OSCORE Traffic continuing to use <i>recipient_id</i> will then fail.</p>
<p><b>Function: coap_delete_oscore_conf()</b></p>
<p>The <b>coap_delete_oscore_conf</b>() function is used to free off the coap_oscore_conf_t structure <i>oscore_conf</i> as returned by <b>coap_new_oscore_conf</b>(). Normally this function never needs to be called as <i>oscore_conf</i> is freed off by the call the client or server setup functions.</p>
<p><b>Function: coap_new_client_session_oscore()</b></p>
<p>The <b>coap_new_client_session_oscore</b>() is basically the same as <b>coap_new_client_session</b>(3), but has an additional parameter <i>oscore_conf</i> that is created by <b>coap_new_oscore_conf</b>(). This function creates a client endpoint for a specific <i>context</i> and initiates a new client session to the specified <i>server</i> using the CoAP protocol <i>proto</i> and OSCORE protected by the <i>oscore_conf</i> definition (which is freed off by this call). If the port is set to 0 in <i>server</i>, then the default CoAP port is used. Normally <i>local_if</i> would be set to NULL, but by specifying <i>local_if</i> the source of the network session can be bound to a specific IP address or port. The session will initially have a reference count of 1.</p>
<p><b>Function: coap_new_client_session_oscore_psk()</b></p>
<p>The <b>coap_new_client_session_oscore_psk</b>() is basically the same as <b>coap_new_client_session_psk2</b>(3), but has an additional parameter <i>oscore_conf</i> that is created by <b>coap_new_oscore_conf</b>(). This function, for a specific <i>context</i>, is used to configure the TLS context using the <i>setup_data</i> variables as defined in the coap_dtls_cpsk_t structure in the newly created endpoint session - see <b>coap_encryption</b>(3), as well as OSCORE protected by the <i>oscore_conf</i> definition (which is freed off by this call). The connection is to the specified <i>server</i> using the CoAP protocol <i>proto</i>. If the port is set to 0 in <i>server</i>, then the default CoAP port is used. Normally <i>local_if</i> would be set to NULL, but by specifying <i>local_if</i> the source of the network session can be bound to a specific IP address or port. The session will initially have a reference count of 1.</p>
<p><b>Function: coap_new_client_session_oscore_pki()</b></p>
<p>The <b>coap_new_client_session_oscore_pki</b>() is basically the same as <b>coap_new_client_session_pki</b>(3), but has an additional parameter <i>oscore_conf</i> that is created by <b>coap_new_oscore_conf</b>(). This function, for a specific <i>context</i>, is used to configure the TLS context using the <i>setup_data</i> variables as defined in the coap_dtls_pki_t structure in the newly created endpoint session - see <b>coap_encryption</b>(3), as well as OSCORE protected by the <i>oscore_conf</i> definition (which is freed off by this call). The connection is to the specified <i>server</i> using the CoAP protocol <i>proto</i>. If the port is set to 0 in <i>server</i>, then the default CoAP port is used. Normally <i>local_if</i> would be set to NULL, but by specifying <i>local_if</i> the source of the network session can be bound to a specific IP address or port. The session will initially have a reference count of 1.</p>
<p><b>Function: coap_context_oscore_server()</b></p>
<p>The <b>coap_context_oscore_server</b>() function is used to enable the server to support OSCORE incoming sessions. It updates <i>context</i> with the OSCORE configure <i>oscore_conf</i> (which is freed off by this call).</p> <h2>RETURN VALUES</h2>
<p><b>coap_new_client_session_oscore</b>(), <b>coap_new_client_session_oscore_psk</b>() and <b>coap_new_client_session_oscore_pki</b>() return a newly created client session or NULL if there is a malloc or parameter failure.</p>
<p><b>coap_new_oscore_conf</b>() returns a <i>coap_oscore_conf_t</i> or NULL on failure.</p>
<p><b>coap_context_oscore_server</b>(), <b>coap_delete_oscore_conf</b>(), <b>coap_new_oscore_recipient</b>() and <b>coap_delete_oscore_recipient</b>() return 0 on failure, 1 on success.</p> <h2>EXAMPLES</h2>
<p><b>Client Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;stdio.h&gt;
static uint8_t oscore_config[] =
    &quot;master_secret,hex,\&quot;0102030405060708090a0b0c0d0e0f10\&quot;\n&quot;
    &quot;master_salt,hex,\&quot;9e7ca92223786340\&quot;\n&quot;
    &quot;server_id,ascii,\&quot;client\&quot;\n&quot;
    &quot;recipient_id,ascii,\&quot;server\&quot;\n&quot;
    &quot;replay_window,integer,30\n&quot;
    &quot;aead_alg,integer,10\n&quot;
    &quot;hkdf_alg,integer,-10\n&quot;
    ;
static FILE *oscore_seq_num_fp = NULL;
/* Not a particularly safe place to keep next Sender Sequence Number ... */
static const char *oscore_seq_save_file = &quot;/tmp/client.seq&quot;;
static int
oscore_save_seq_num(uint64_t sender_seq_num, void *param COAP_UNUSED) {
  if (oscore_seq_num_fp) {
    rewind(oscore_seq_num_fp);
    fprintf(oscore_seq_num_fp, &quot;%lu\n&quot;, sender_seq_num);
    fflush(oscore_seq_num_fp);
  }
  return 1;
}
static coap_session_t *
setup_client_session(struct in_addr ip_address) {
  coap_session_t *session;
  coap_address_t server;
  /* See coap_context(3) */
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  coap_address_init(&amp;server);
  server.addr.sa.sa_family = AF_INET;
  server.addr.sin.sin_addr = ip_address;
  server.addr.sin.sin_port = htons(5683);
  if (coap_oscore_is_supported()) {
    coap_str_const_t config = { sizeof(oscore_config), oscore_config };
    uint64_t start_seq_num = 0;
    coap_oscore_conf_t *oscore_conf;
    if (oscore_seq_save_file) {
      oscore_seq_num_fp = fopen(oscore_seq_save_file, &quot;r+&quot;);
      if (oscore_seq_num_fp == NULL) {
        /* Try creating it */
        oscore_seq_num_fp = fopen(oscore_seq_save_file, &quot;w+&quot;);
        if (oscore_seq_num_fp == NULL) {
          coap_log_err(&quot;OSCORE save restart info file error: %s\n&quot;,
                       oscore_seq_save_file);
          return NULL;
        }
      }
      fscanf(oscore_seq_num_fp, &quot;%ju&quot;, &amp;start_seq_num);
    }
    oscore_conf = coap_new_oscore_conf(config, oscore_save_seq_num,
                                       NULL, start_seq_num);
    if (!oscore_conf) {
      coap_free_context(context);
      return NULL;
    }
    session = coap_new_client_session_oscore(context, NULL, &amp;server,
                                             COAP_PROTO_UDP, oscore_conf);
  } else {
    session = coap_new_client_session(context, NULL, &amp;server, COAP_PROTO_UDP);
  }
  if (!session) {
    coap_free_context(context);
    return NULL;
  }
  /* The context is in session-&gt;context */
  return session;
}</pre> <p><b>Server Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
static uint8_t oscore_config[] =
    &quot;master_secret,hex,\&quot;0102030405060708090a0b0c0d0e0f10\&quot;\n&quot;
    &quot;master_salt,hex,\&quot;9e7ca92223786340\&quot;\n&quot;
    &quot;sender_id,ascii,\&quot;server\&quot;\n&quot;
    &quot;recipient_id,ascii,\&quot;client\&quot;\n&quot;
    &quot;replay_window,integer,30\n&quot;
    &quot;aead_alg,integer,10\n&quot;
    &quot;hkdf_alg,integer,-10\n&quot;
    ;
static FILE *oscore_seq_num_fp = NULL;
/* Not a particularly safe place to keep next Sender Sequence Number ... */
static const char *oscore_seq_save_file = &quot;/tmp/server.seq&quot;;
static int
oscore_save_seq_num(uint64_t sender_seq_num, void *param COAP_UNUSED) {
  if (oscore_seq_num_fp) {
    rewind(oscore_seq_num_fp);
    fprintf(oscore_seq_num_fp, &quot;%lu\n&quot;, sender_seq_num);
    fflush(oscore_seq_num_fp);
  }
  return 1;
}
static int
setup_context(void) {
  /* See coap_context(3) */
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return 0;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  if (coap_oscore_is_supported()) {
    coap_str_const_t config = { sizeof(oscore_config), oscore_config };
    uint64_t start_seq_num = 0;
    coap_oscore_conf_t *oscore_conf;
    if (oscore_seq_save_file) {
      oscore_seq_num_fp = fopen(oscore_seq_save_file, &quot;r+&quot;);
      if (oscore_seq_num_fp == NULL) {
        /* Try creating it */
        oscore_seq_num_fp = fopen(oscore_seq_save_file, &quot;w+&quot;);
        if (oscore_seq_num_fp == NULL) {
          coap_log_err(&quot;OSCORE save restart info file error: %s\n&quot;,
                       oscore_seq_save_file);
          return 0;
        }
      }
      fscanf(oscore_seq_num_fp, &quot;%ju&quot;, &amp;start_seq_num);
    }
    oscore_conf = coap_new_oscore_conf(config, oscore_save_seq_num,
                                       NULL, start_seq_num);
    if (!oscore_conf) {
      coap_free_context(context);
      return 0;
    }
    coap_context_oscore_server(context, oscore_conf);
  }
  return 1;
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_endpoint_client</b>(3), <b>coap_endpoint_server</b>(3), <b>coap-oscore-conf</b>(5) and <b>coap_supported</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8613: Object Security for Constrained RESTful Environments (OSCORE)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
