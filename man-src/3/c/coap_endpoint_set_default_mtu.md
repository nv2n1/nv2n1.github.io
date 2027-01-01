---
title: "coap_endpoint_set_default_mtu(3)"
name: "coap_endpoint_set_default_mtu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_endpoint_set_default_mtu/"
description: "coap_endpoint_set_default_mtu – Work with CoAP server endpoints"
---

<p>coap_endpoint_server, coap_context_set_pki, coap_context_set_pki_root_cas, coap_context_set_psk2, coap_new_endpoint, coap_free_endpoint, coap_endpoint_set_default_mtu, coap_join_mcast_group_intf, coap_mcast_per_resource - Work with CoAP server endpoints</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_context_set_pki(coap_context_t *context, const coap_dtls_pki_t *setup_data);
int coap_context_set_pki_root_cas(coap_context_t *context, const char *ca_file, const char *ca_dir);
int coap_context_set_psk2(coap_context_t *context, coap_dtls_spsk_t *setup_data);
coap_endpoint_t *coap_new_endpoint(coap_context_t *context, const coap_address_t *listen_addr, coap_proto_t proto);
void coap_free_endpoint(coap_endpoint_t *endpoint);
void coap_endpoint_set_default_mtu(coap_endpoint_t *endpoint, unsigned mtu);
int coap_join_mcast_group_intf(coap_context_t *context, const char *groupname, const char *ifname);
void coap_mcast_per_resource(coap_context_t *context);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page focuses on the setting up of a CoAP server endpoint. For a CoAP client endpoint, see <b>coap_endpoint_client</b>(3).</p>
<p>The CoAP stack’s global state is stored in a coap_context_t <i>context</i> object. Resources, Endpoints and Sessions are associated with this <i>context</i> object. There can be more than one coap_context_t object per application, it is up to the application to manage each one accordingly.</p>
<p>A CoAP <i>session</i> maintains the state of an ongoing connection between a Client and Server which is stored in a coap_session_t <i>session</i> object. A CoAP <i>session</i> is tracked by local port, CoAP protocol, remote IP address and remote port, or in the case of Unix Domain sockets, the local path and the remote path.</p>
<p>The <i>session</i> network traffic can be encrypted or un-encrypted if there is an underlying TLS library.</p>
<p>If (D)TLS is going to be used for encrypting the network traffic, then the (D)TLS information for Pre-Shared Keys (PSK) or Public Key Infrastructure (PKI) needs to be configured before any network traffic starts to flow. For Servers, this has to be done before the Endpoint is created.</p>
<p>For Servers, all the encryption information is held internally by the (D)TLS context level and the CoAP <i>context</i> level as the Server is listening for new incoming traffic based on the Endpoint definition. The (D)TLS and CoAP <i>session</i> will not get built until the new traffic starts, which is done by the libcoap library.</p>
<p>In principle the set-up sequence for CoAP Servers looks like</p>
 <pre>coap_new_context()
coap_context_set_pki_root_cas() - if the root CAs need to be updated and using PKI
coap_context_set_pki() and/or coap_context_set_psk2() - if encryption is required
coap_new_endpoint()</pre> <p>Multiple endpoints can be set up per <i>context</i>, each listening for a new traffic flow with different TCP/UDP protocols, (D)TLS protocols, port numbers, Unix pathnames etc. When a new traffic flow is started, then the CoAP library will create and start a new server <i>session</i>.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_context_set_pki()</b></p>
<p>The <b>coap_context_set_pki</b>() function, for a specific <i>context</i>, is used to configure the (D)TLS context using the <i>setup_data</i> PKI variables as defined in the coap_dtls_pki_t structure - see <b>coap_encryption</b>(3). This should not be used for setting up client sessions.</p>
<p><b>Function: coap_context_set_pki_root_cas()</b></p>
<p>The <b>coap_context_set_pki_root_cas</b>() function is used to define a set of root CAs to be used instead of the default set of root CAs provided as a part of the TLS library. <i>ca_file</i> points to a PEM encoded file containing the list of CAs. <i>ca_file</i> can be NULL. <i>ca_dir</i> points to a directory containing a set of PEM encoded files containing rootCAs. <i>ca_dir</i> can be NULL. One or both of <i>ca_file</i> and <i>ca_dir</i> must be set. <b>NOTE:</b> Some TLS libraries send the full list of CAs added by this function during the (D)TLS session setup handshakes. To stop this, either provide a single CA using the <i>ca_file</i> definition in <i>pki_key</i> in <i>setup_data</i> variable when calling <b>coap_context_set_pki</b>(), or set <i>check_common_ca</i> to 0 in <i>setup_data</i> variable. See <b>coap_encryption</b>(3).</p>
<p><b>Function: coap_context_set_psk2()</b></p>
<p>The <b>coap_context_set_psk2</b>() function is used to configure the (D)TLS context using the <i>setup_data</i> PSK variables as defined in the coap_dtls_spsk_t structure - see <b>coap_encryption</b>(3). This function can only be used for servers as <i>setup_data</i> provides a <i>hint</i>, not an <i>identity</i>.</p>
<p><b>Function: coap_new_endpoint()</b></p>
<p>The <b>coap_new_endpoint</b>() function creates a new endpoint for <i>context</i> that is listening for new traffic as defined in <i>listen_addr</i> (see <b>coap_address_t</b>(3)). If the address family is AF_INET or AF_INET6, then it listens on the IP address and port number defined by <i>listen_addr</i>. If the port number is 0, then the default CoAP port is used. If the address family is AF_UNIX, then it listens on the defined unix domain path which has to be unique per endpoint. This unique unix domain path will get deleted on clean application exit.</p>
<p>Different CoAP protocols can be defined for <i>proto</i> - the current supported list is:</p>
 <pre>COAP_PROTO_UDP
COAP_PROTO_DTLS
COAP_PROTO_TCP
COAP_PROTO_TLS
COAP_PROTO_WS
COAP_PROTO_WSS</pre> <p><b>coap_tcp_is_supported</b>(3), <b>coap_dtls_is_supported</b>(3), <b>coap_tls_is_supported</b>(3), <b>coap_ws_is_supported</b>(3) and <b>coap_wss_is_supported</b>(3) can be used for checking whether the underlying TCP, (D)TLS or WebSocket protocol support is available. See <b>coap_tls_library(3)</b> for further information on the types of (D)TLS sessions supported.</p>
<p>When traffic starts to come in from a client, a server CoAP session is created associated with this endpoint. This CoAP session is created with a reference count of 0. This means that if the server session is not used for 5 minutes, then it will get completely freed off. See <b>coap_session_reference</b>(3) and <b>coap_session_release</b>(3) for further information.</p>
<p><b>Function: coap_free_endpoint()</b></p>
<p>The <b>coap_free_endpoint</b>() function must be used to free off the <i>endpoint</i>. It clears out all the sessions associated with this endpoint along with any data associated with the sessions as well as deleting the unix domain path if the address family is AF_UNIX.</p>
<p><b>Function: coap_endpoint_set_default_mtu()</b></p>
<p>The <b>coap_endpoint_set_default_mtu</b>() function is used to set the MTU size (the maximum message size) of the data in a packet, excluding any IP or TCP/UDP overhead to <i>mtu</i> for the <i>endpoint</i>. A sensible default is 1280.</p>
<p><b>Function: coap_join_mcast_group_intf()</b></p>
<p>The <b>coap_join_mcast_group_intf</b>() function is used to join the currently defined endpoints that are UDP, associated with <i>context</i>, to the defined multicast group <i>groupname</i>. If <i>ifname</i> is not NULL, then the multicast group is associated with this interface, otherwise the underlying O/S will choose the first appropriate interface. When the endpoint is freed off, the associated multicast group will be removed. The registered multicast addresses for CoAP are 224.0.1.187, ff0x::fd (Variable-Scope) - i.e. ff02::fd (Link-Local) and ff05::fd (Site-Local).</p>
<p><b>NOTE:</b> multicast is not supported for address family type AF_UNIX.</p>
<p><b>Function: coap_mcast_per_resource()</b></p>
<p>The <b>coap_mcast_per_resource</b>() function enables mcast to be controlled on a per resource basis giving the server application flexibility in how to respond to mcast requests. With this enabled, this is done through additional flag definitions when setting up each resource. See <b>coap_resource</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>coap_context_set_pki</b>(), <b>coap_context_set_pki_root_cas</b>() and <b>coap_context_set_psk2</b>() return 1 on success, 0 on failure.</p>
<p><b>coap_new_endpoint</b>() returns a newly created endpoint or NULL if there is a creation failure.</p>
<p><b>coap_join_mcast_group_intf</b>() returns 0 on success, -1 on failure.</p> <h2>EXAMPLES</h2>
<p><b>CoAP Server Non-Encrypted Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
static coap_context_t *
setup_server_context(void) {
  coap_endpoint_t *endpoint;
  coap_address_t listen_addr;
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* See coap_address(3) */
  coap_address_init(&amp;listen_addr);
  listen_addr.addr.sa.sa_family = AF_INET;
  listen_addr.addr.sin.sin_port = htons(5683);
  endpoint = coap_new_endpoint(context, &amp;listen_addr, COAP_PROTO_UDP);
  if (!endpoint) {
    coap_free_context(context);
    return NULL;
  }
  /* Initialize resources - See coap_resource(3) init_resources() example */
  return context;
}</pre> <p><b>CoAP Server Non-Encrypted Unix Domain Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
/* This need to be unique per endpoint */
#define UNIX_DOMAIN_LISTEN_DGRAM &quot;/tmp/server.dgram&quot;
static coap_context_t *
setup_server_context(void) {
  coap_endpoint_t *endpoint;
  coap_address_t listen_addr;
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* See coap_address(3) */
  coap_address_set_unix_domain(&amp;listen_addr,
                               (const uint8_t *)UNIX_DOMAIN_LISTEN_DGRAM,
                               strlen(UNIX_DOMAIN_LISTEN_DGRAM));
  /* Only do this if you know it is safe to do so */
  unlink(listen_addr.addr.cun.sun_path);
  endpoint = coap_new_endpoint(context, &amp;listen_addr, COAP_PROTO_UDP);
  if (!endpoint) {
    coap_free_context(context);
    return NULL;
  }
  /* Initialize resources - See coap_resource(3) init_resources() example */
  return context;
}</pre> <p><b>CoAP Server DTLS PKI Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
typedef struct valid_cns_t {
  size_t count;
  char **cn_list;
} valid_cns_t;
/*
 * Common Name (CN) Callback verifier
 */
static int
verify_cn_callback(const char *cn,
                   const uint8_t *asn1_public_cert,
                   size_t asn1_length,
                   coap_session_t *c_session,
                   unsigned depth,
                   int validated,
                   void *arg) {
  valid_cns_t *valid_cn_list = (valid_cns_t *)arg;
  size_t i;
  /* Remove (void) definition if variable is used */
  (void)asn1_public_cert;
  (void)asn1_length;
  (void)c_session;
  (void)depth;
  (void)validated;
  /* Check that the CN is valid */
  for (i = 0; i &lt; valid_cn_list-&gt;count; i++) {
    if (!strcasecmp(cn, valid_cn_list-&gt;cn_list[i])) {
      return 1;
    }
  }
  return 0;
}
typedef struct sni_def_t {
  char *sni;
  coap_dtls_key_t key;
} sni_def_t;
typedef struct valid_snis_t {
  size_t count;
  sni_def_t *sni_list;
} valid_snis_t;
/*
 * Subject Name Identifier (SNI) callback verifier
 */
static coap_dtls_key_t *
verify_pki_sni_callback(const char *sni,
                        void *arg) {
  valid_snis_t *valid_sni_list = (valid_snis_t *)arg;
  size_t i;
  /* Check that the SNI is valid */
  for (i = 0; i &lt; valid_sni_list-&gt;count; i++) {
    if (!strcasecmp(sni, valid_sni_list-&gt;sni_list[i].sni)) {
      return &amp;valid_sni_list-&gt;sni_list[i].key;
    }
  }
  return NULL;
}
/*
 * Set up PKI encryption information
 */
static coap_context_t *
setup_server_context_pki(const char *public_cert_file,
                         const char *private_key_file,
                         const char *ca_file,
                         valid_cns_t *valid_cn_list,
                         valid_snis_t *valid_sni_list) {
  coap_endpoint_t *endpoint;
  coap_address_t listen_addr;
  coap_dtls_pki_t dtls_pki;
  coap_context_t *context;
  /* See coap_tls_library(3) */
  if (!coap_dtls_is_supported())
    return NULL;
  context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  memset(&amp;dtls_pki, 0, sizeof(dtls_pki));
  /* see coap_encryption(3) */
  dtls_pki.version                 = COAP_DTLS_PKI_SETUP_VERSION;
  dtls_pki.verify_peer_cert        = 1;
  dtls_pki.check_common_ca         = 1;
  dtls_pki.allow_self_signed       = 1;
  dtls_pki.allow_expired_certs     = 1;
  dtls_pki.cert_chain_validation   = 1;
  dtls_pki.cert_chain_verify_depth = 1;
  dtls_pki.check_cert_revocation   = 1;
  dtls_pki.allow_no_crl            = 1;
  dtls_pki.allow_expired_crl       = 1;
  dtls_pki.allow_bad_md_hash       = 0;
  dtls_pki.allow_short_rsa_length  = 0;
  dtls_pki.is_rpk_not_cert         = 0; /* Set to 1 if RPK */
  dtls_pki.validate_cn_call_back   = verify_cn_callback;
  dtls_pki.cn_call_back_arg        = valid_cn_list;
  dtls_pki.validate_sni_call_back  = verify_pki_sni_callback;
  dtls_pki.sni_call_back_arg       = valid_sni_list;
  dtls_pki.additional_tls_setup_call_back = NULL;
  dtls_pki.client_sni              = NULL;
  dtls_pki.pki_key.key_type        = COAP_PKI_KEY_PEM;
  dtls_pki.pki_key.key.pem.ca_file = ca_file;
  dtls_pki.pki_key.key.pem.public_cert = public_cert_file;
  dtls_pki.pki_key.key.pem.private_key = private_key_file;
  if (coap_context_set_pki(context, &amp;dtls_pki)) {
    coap_free_context(context);
    return NULL;
  }
  /* See coap_address(3) */
  coap_address_init(&amp;listen_addr);
  listen_addr.addr.sa.sa_family = AF_INET;
  listen_addr.addr.sin.sin_port = htons(5684);
  endpoint = coap_new_endpoint(context, &amp;listen_addr, COAP_PROTO_DTLS);
  if (!endpoint) {
    coap_free_context(context);
    return NULL;
  }
  /* Initialize resources - See coap_resource(3) init_resources() example */
  return context;
}</pre> <p><b>CoAP Server DTLS PSK Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
typedef struct id_def_t {
  char *id;
  coap_bin_const_t key;
} id_def_t;
typedef struct valid_ids_t {
  int count;
  id_def_t *id_list;
} valid_ids_t;
/*
 * PSK Identity Pre-Shared Key selection Callback function
 */
static const coap_bin_const_t *
verify_id_callback(coap_bin_const_t *identity,
                   coap_session_t *c_session,
                   void *arg) {
  valid_ids_t *valid_id_list = (valid_ids_t *)arg;
  int i;
  /* Remove (void) definition if variable is used */
  (void)c_session;
  /* Check that the Identity is valid */
  for (i = 0; i &lt; valid_id_list-&gt;count; i++) {
    if (!strcasecmp((const char *)identity-&gt;s, valid_id_list-&gt;id_list[i].id)) {
      return &amp;valid_id_list-&gt;id_list[i].key;
    }
  }
  return NULL;
}
typedef struct sni_psk_def_t {
  char *sni;
  coap_dtls_spsk_info_t psk_info;
} sni_psk_def_t;
typedef struct valid_psk_snis_t {
  int count;
  sni_psk_def_t *sni_list;
} valid_psk_snis_t;
/*
 * PSK Subject Name Identifier (SNI) callback verifier
 */
static const coap_dtls_spsk_info_t *
verify_psk_sni_callback(const char *sni,
                        coap_session_t *c_session,
                        void *arg) {
  valid_psk_snis_t *valid_sni_list = (valid_psk_snis_t *)arg;
  int i;
  /* Remove (void) definition if variable is used */
  (void)c_session;
  /* Check that the SNI is valid */
  for (i = 0; i &lt; valid_sni_list-&gt;count; i++) {
    if (!strcasecmp(sni, valid_sni_list-&gt;sni_list[i].sni)) {
      return &amp;valid_sni_list-&gt;sni_list[i].psk_info;
    }
  }
  return NULL;
}
static coap_context_t *
setup_server_context_psk(const char *hint,
                         const uint8_t *key,
                         unsigned int key_len,
                         valid_ids_t *valid_id_list,
                         valid_psk_snis_t *valid_sni_list) {
  coap_endpoint_t *endpoint;
  coap_address_t listen_addr;
  coap_context_t *context;
  coap_dtls_spsk_t dtls_psk;
  /* See coap_tls_library(3) */
  if (!coap_dtls_is_supported())
    return NULL;
  context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  memset(&amp;dtls_psk, 0, sizeof(dtls_psk));
  /* see coap_encryption(3) */
  dtls_psk.version                 = COAP_DTLS_SPSK_SETUP_VERSION;
  dtls_psk.validate_id_call_back   = verify_id_callback;
  dtls_psk.id_call_back_arg        = valid_id_list;
  dtls_psk.validate_sni_call_back  = verify_psk_sni_callback;
  dtls_psk.sni_call_back_arg       = valid_sni_list;
  dtls_psk.psk_info.hint.s         = (const uint8_t *)hint;
  dtls_psk.psk_info.hint.length    = hint ? strlen(hint) : 0;
  dtls_psk.psk_info.key.s          = key;
  dtls_psk.psk_info.key.length     = key_len;
  if (coap_context_set_psk2(context, &amp;dtls_psk)) {
    coap_free_context(context);
    return NULL;
  }
  /* See coap_address(3) */
  coap_address_init(&amp;listen_addr);
  listen_addr.addr.sa.sa_family = AF_INET;
  listen_addr.addr.sin.sin_port = htons(5684);
  endpoint = coap_new_endpoint(context, &amp;listen_addr, COAP_PROTO_DTLS);
  if (!endpoint) {
    coap_free_context(context);
    return NULL;
  }
  /* Initialize resources - See coap_resource(3) init_resources() example */
  return context;
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_address</b>(3), <b>coap_block</b>(3), <b>coap_context</b>(3), <b>coap_encryption</b>(3), <b>coap_endpoint_client</b>(3), <b>coap_resource</b>(3), <b>coap_session</b>(3) and <b>coap_tls_library</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
