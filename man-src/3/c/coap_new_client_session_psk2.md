---
title: "coap_new_client_session_psk2(3)"
name: "coap_new_client_session_psk2"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_new_client_session_psk2/"
description: "coap_endpoint_client, coap_new_client_session, coap_new_client_session_psk2, coap_new_client_session_pki, coap_session_set_mtu, coap_session_max_pdu_size, coap_mcast_set_hops – Work with CoAP client endpoints"
---

<p>coap_endpoint_client, coap_new_client_session, coap_new_client_session_psk2, coap_new_client_session_pki, coap_session_set_mtu, coap_session_max_pdu_size, coap_mcast_set_hops – Work with CoAP client endpoints</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_session_t *coap_new_client_session(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto);
coap_session_t *coap_new_client_session_psk2(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto, coap_dtls_cpsk_t *setup_data);
coap_session_t *coap_new_client_session_pki(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto, coap_dtls_pki_t *setup_data);
void coap_session_set_mtu(coap_session_t *session, unsigned mtu);
size_t coap_session_max_pdu_size(const coap_session_t *session);
int coap_mcast_set_hops(coap_session_t *session, size_t hops);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page focuses on the setting up of a CoAP client endpoint and hence creation of a CoAP <i>session</i> used to connect to a server. For a CoAP server endpoint, see <b>coap_endpoint_server</b>(3). There is no need to call <b>coap_new_endpoint</b>(3) for a client as well as one of the <b>coap_new_client_server</b>*() functions.</p>
<p>The CoAP stack’s global state is stored in a coap_context_t <i>context</i> object. Resources, Endpoints and Sessions are associated with this <i>context</i> object. There can be more than one coap_context_t object per application, it is up to the application to manage each one accordingly.</p>
<p>A CoAP <i>session</i> maintains the state of an ongoing connection between a Client and Server which is stored in a coap_session_t <i>session</i> object. A CoAP <i>session</i> is tracked by local port, CoAP protocol, remote IP address and remote port, or in the case of Unix Domain sockets, the local path and the remote path.</p>
<p>The <i>session</i> network traffic can be encrypted or un-encrypted if there is an underlying TLS library.</p>
<p>If (D)TLS is going to be used for encrypting the network traffic, then the (D)TLS information for Pre-Shared Keys (PSK) or Public Key Infrastructure (PKI) needs to be configured before any network traffic starts to flow. For Clients, this is done during the Client <i>session</i> set up.</p>
<p>For Clients, all the encryption information can be held at the (D)TLS context and CoAP <i>context</i> levels, or at the (D)TLS session and CoAP <i>session</i> levels. If defined at the <i>context</i> level, then when a <i>session</i> is created, it will inherit the <i>context</i> definitions, unless they have separately been defined for the <i>session</i> level, in which case the <i>session</i> version will get used. Typically the information will be configured at the <i>session</i> level for Clients.</p>
<p>In principle the set-up sequence for CoAP client endpoints looks like</p>
 <pre>coap_new_context()
coap_context_set_pki_root_cas() - if the root CAs need to be updated and using PKI
coap_new_client_session(), coap_new_client_session_pki() or coap_new_client_session_psk2()</pre> <p>Multiple client endpoints and hence sessions are supported per <i>context</i>.</p>
<p>Different CoAP protocols can be defined for <i>proto</i> - the current supported list is:</p>
 <pre>COAP_PROTO_UDP
COAP_PROTO_DTLS
COAP_PROTO_TCP
COAP_PROTO_TLS
COAP_PROTO_WS
COAP_PROTO_WSS</pre> <p><b>coap_tcp_is_supported</b>(3), <b>coap_dtls_is_supported</b>(3), <b>coap_tls_is_supported</b>(3), <b>coap_ws_is_supported</b>(3) and <b>coap_wss_is_supported</b>(3) can be used for checking whether the underlying TCP, (D)TLS or WebSocket protocol support is available. See <b>coap_tls_library(3)</b> for further information on the types of (D)TLS sessions supported.</p>
<p>Libcoap supports 3 different socket types:</p>
 <pre>AF_INET  IPv4 IP addresses and ports
AF_INET6 IPv6 IP addresses and ports and can be dual IPv4/IPv6 stacked
AF_UNIX  Unix Domain using file path names</pre> <p>For AF_INET and AF_INET6, the client does not need to specify a local IP address and/or port as default values will get filled in. However for AF_UNIX, the local pathname must be provided and must be unique per client session. This unique local pathname will get deleted on the session being properly closed at application exit.</p>
<p>The client must specify IP and port when defining the <b>coap_address_t</b> (see <b>coap_address_t</b>(3)) for the remote end of the session if AF_INET or AF_INET6. If port is 0, then the default CoAP port is used instead. If AF_UNIX, the unix domain path to connect to must be specified.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_new_client_session()</b></p>
<p>The <b>coap_new_client_session</b>() function creates a client endpoint for a specific <i>context</i> and initiates a new client session to the specified <i>server</i> using the CoAP protocol <i>proto</i> as defined above. If the port is set to 0 in <i>server</i> (for AF_INET or AF_INET6), then the default CoAP port is used.</p>
<p>Normally <i>local_if</i> would be set to NULL, but by specifying <i>local_if</i> the source of the network session can be bound to a specific IP address or port. For AF_UNIX, <i>local_if</i> must be specified pointing to an appropriate <b>coap_address_t</b>. If <i>local_if</i> is defined, the address families for <i>local_if</i> and <i>server</i> must be identical. The session will initially have a reference count of 1.</p>
<p>To stop using a client session, the reference count must be decremented to 0 by calling <b>coap_session_release</b>(3). See <b>coap_session</b>(3). This will remove the client endpoint’s <i>session</i> and all its associated information.</p>
<p><b>Function: coap_new_client_session_pki()</b></p>
<p>The <b>coap_new_client_session_pki</b>() function, for a specific <i>context</i>, is used to configure the (D)TLS context using the <i>setup_data</i> variables as defined in the coap_dtls_pki_t structure in the newly created endpoint session - see <b>coap_encryption</b>(3). The connection is to the specified <i>server</i> using the CoAP protocol <i>proto</i> as defined above. If the port is set to 0 in <i>server</i> (for AF_INET or AF_INET6), then the default CoAP port is used.</p>
<p>Normally <i>local_if</i> would be set to NULL, but by specifying <i>local_if</i> the source of the network session can be bound to a specific IP address or port. For AF_UNIX, <i>local_if</i> must be specified pointing to an appropriate <b>coap_address_t</b>. If <i>local_if</i> is defined, the address families for <i>local_if</i> and <i>server</i> must be identical. The session will initially have a reference count of 1.</p>
<p>To stop using a client session, the reference count must be decremented to 0 by calling <b>coap_session_release</b>(3). See <b>coap_session</b>(3). This will remove the client endpoint’s <i>session</i> and all its associated information.</p>
<p><b>Function: coap_new_client_session_psk2()</b></p>
<p>The <b>coap_new_client_session_psk2</b>() function, for a specific <i>context</i>, is used to configure the (D)TLS context using the <i>setup_data</i> variables as defined in the coap_dtls_cpsk_t structure in the newly created endpoint session - see <b>coap_encryption</b>(3). The connection is to the specified <i>server</i> using the CoAP protocol <i>proto</i> as defined above. If the port is set to 0 in <i>server</i> (for AF_INET or AF_INET6), then the default CoAP port is used.</p>
<p>Normally <i>local_if</i> would be set to NULL, but by specifying <i>local_if</i> the source of the network session can be bound to a specific IP address or port. For AF_UNIX, <i>local_if</i> must be specified pointing to an appropriate <b>coap_address_t</b>. If <i>local_if</i> is defined, the address families for <i>local_if</i> and <i>server</i> must be identical. The session will initially have a reference count of 1.</p>
<p>To stop using a client session, the reference count must be decremented to 0 by calling <b>coap_session_release</b>(3). See <b>coap_session</b>(3). This will remove the client endpoint’s <i>session</i> and all its associated information.</p>
<p><b>Function: coap_session_set_mtu()</b></p>
<p>The <b>coap_session_set_mtu</b>() function is used to set the MTU size (the maximum message size) of the data in a packet, excluding any IP or TCP/UDP overhead to <i>mtu</i> for the client endpoint’s <i>session</i>. The default MTU is 1152.</p>
<p><b>Function: coap_session_max_pdu_size()</b></p>
<p>The <b>coap_session_max_pdu_size</b>() function is used to get the maximum MTU size of the data for the client endpoint’s <i>session</i>.</p>
<p><b>Function: coap_mcast_set_hops()</b></p>
<p>The <b>coap_mcast_set_hops</b>() function is used to set the maximum number of <i>hops</i> (ttl) that a transmitted multicast packet can pass through before getting dropped (default is 1, so that the ttl expires after decrementing if the packet is trying to pass out of the local network) for the specified <i>session</i>.</p> <h2>RETURN VALUES</h2>
<p><b>coap_new_client_session</b>(), <b>coap_new_client_session_psk2</b>(), <b>coap_new_client_session_pki</b>() return a newly created client. session or NULL if there is a creation failure.</p>
<p><b>coap_session_max_pdu_size</b>() returns the MTU size.</p>
<p><b>coap_mcast_set_hops</b>() returns 1 on success, else 0 on failure.</p> <h2>EXAMPLES</h2>
<p><b>CoAP Client Non-Encrypted Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;netinet/in.h&gt;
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
  /* See coap_address(3) */
  coap_address_init(&amp;server);
  server.addr.sa.sa_family = AF_INET;
  server.addr.sin.sin_addr = ip_address;
  server.addr.sin.sin_port = htons(5683);
  session = coap_new_client_session(context, NULL, &amp;server, COAP_PROTO_UDP);
  if (!session) {
    coap_free_context(context);
    return NULL;
  }
  /* The context is in session-&gt;context */
  return session;
}</pre> <p><b>CoAP Client Non-Encrypted Unix Domain Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
static coap_session_t *
setup_client_session(const char *server_ud) {
  coap_session_t *session;
  coap_address_t server;
  coap_address_t local;
  /* See coap_context(3) */
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* See coap_address(3) */
  coap_address_init(&amp;server);
  server.addr.sa.sa_family = AF_UNIX;
  snprintf(server.addr.cun.sun_path, sizeof(server.addr.cun.sun_path),
           &quot;%s&quot;, server_ud);
  /* Need to have a uniquely named local address */
  coap_address_init(&amp;local);
  local.addr.sa.sa_family = AF_UNIX;
  snprintf(local.addr.cun.sun_path, sizeof(server.addr.cun.sun_path),
           &quot;/tmp/client.%d&quot;, getpid());
  /* Only do this if you know it is safe to do so */
  unlink(local.addr.cun.sun_path);
  session = coap_new_client_session(context, &amp;local, &amp;server, COAP_PROTO_UDP);
  if (!session) {
    coap_free_context(context);
    return NULL;
  }
  /* The context is in session-&gt;context */
  return session;
}</pre> <p><b>CoAP Client PKI Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
#include &lt;netinet/in.h&gt;
static int
verify_cn_callback(const char *cn,
                   const uint8_t *asn1_public_cert,
                   size_t asn1_length,
                   coap_session_t *c_session,
                   unsigned int depth,
                   int validated,
                   void *arg) {
  /* Remove (void) definition if variable is used */
  (void)cn;
  (void)asn1_public_cert;
  (void)asn1_length;
  (void)c_session;
  (void)depth;
  (void)validated;
  (void)arg;
  /* Check that the CN is valid */
  /* ... */
  return 1;
}
static char client_sni[256];
static coap_session_t *
setup_client_session_pki(const char *host,
                         struct in_addr ip_address,
                         const char *public_cert_file,
                         const char *private_key_file,
                         const char *ca_file) {
  coap_session_t *session;
  coap_address_t server;
  coap_dtls_pki_t dtls_pki;
  /* See coap_context(3) */
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* See coap_address(3) */
  coap_address_init(&amp;server);
  server.addr.sa.sa_family = AF_INET;
  server.addr.sin.sin_addr = ip_address;
  server.addr.sin.sin_port = htons(5684);
  memset(&amp;dtls_pki, 0, sizeof(dtls_pki));
  snprintf(client_sni, sizeof(client_sni), &quot;%s&quot;, host);
  /* See coap_encryption(3) */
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
  dtls_pki.cn_call_back_arg        = NULL;
  dtls_pki.validate_sni_call_back  = NULL;
  dtls_pki.sni_call_back_arg       = NULL;
  dtls_pki.additional_tls_setup_call_back = NULL;
  dtls_pki.client_sni              = client_sni;
  dtls_pki.pki_key.key_type        = COAP_PKI_KEY_PEM;
  dtls_pki.pki_key.key.pem.ca_file = ca_file;
  dtls_pki.pki_key.key.pem.public_cert = public_cert_file;
  dtls_pki.pki_key.key.pem.private_key = private_key_file;
  session = coap_new_client_session_pki(context, NULL, &amp;server,
                                        COAP_PROTO_DTLS, &amp;dtls_pki);
  if (!session) {
    coap_free_context(context);
    return NULL;
  }
  /* The context is in session-&gt;context */
  return session;
}</pre> <p><b>CoAP Client PSK Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;stdio.h&gt;
#include &lt;netinet/in.h&gt;
#ifndef min
#define min(a,b) ((a) &lt; (b) ? (a) : (b))
#endif
static const coap_dtls_cpsk_info_t *
verify_ih_callback(coap_str_const_t *hint,
                   coap_session_t *c_session,
                   void *arg) {
  coap_dtls_cpsk_info_t *psk_info = (coap_dtls_cpsk_info_t *)arg;
  /* Remove (void) definition if variable is used */
  (void)c_session;
  coap_log_info(&quot;Identity Hint '%.*s' provided\n&quot;, (int)hint-&gt;length, hint-&gt;s);
  /* Just use the defined information for now as passed in by arg */
  return psk_info;
}
static coap_dtls_cpsk_t dtls_psk;
static char client_sni[256];
static coap_session_t *
setup_client_session_psk(const char *host,
                         struct in_addr ip_address,
                         const uint8_t *identity,
                         unsigned int identity_len,
                         const uint8_t *key,
                         unsigned int key_len) {
  coap_session_t *session;
  coap_address_t server;
  /* See coap_context(3) */
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* See coap_address(3) */
  coap_address_init(&amp;server);
  server.addr.sa.sa_family = AF_INET;
  server.addr.sin.sin_addr = ip_address;
  server.addr.sin.sin_port = htons(5684);
  /* See coap_encryption(3) */
  memset(&amp;dtls_psk, 0, sizeof(dtls_psk));
  dtls_psk.version = COAP_DTLS_CPSK_SETUP_VERSION;
  dtls_psk.validate_ih_call_back = verify_ih_callback;
  dtls_psk.ih_call_back_arg = &amp;dtls_psk.psk_info;
  snprintf(client_sni, sizeof(client_sni), &quot;%s&quot;, host);
  dtls_psk.client_sni = client_sni;
  dtls_psk.psk_info.identity.s = identity;
  dtls_psk.psk_info.identity.length = identity_len;
  dtls_psk.psk_info.key.s = key;
  dtls_psk.psk_info.key.length = key_len;
  session = coap_new_client_session_psk2(context, NULL, &amp;server,
                                         COAP_PROTO_DTLS, &amp;dtls_psk);
  if (!session) {
    coap_free_context(context);
    return NULL;
  }
  /* The context is in session-&gt;context */
  return session;
}</pre> <p><b>CoAP Client Anonymous PKI Setup</b></p>
 <pre>#include &lt;coap3/coap.h&gt;
#include &lt;netinet/in.h&gt;
static coap_session_t *
setup_client_session_dtls(struct in_addr ip_address) {
  coap_session_t *session;
  coap_address_t server;
  /* See coap_context(3) */
  coap_context_t *context = coap_new_context(NULL);
  if (!context)
    return NULL;
  /* See coap_block(3) */
  coap_context_set_block_mode(context,
                              COAP_BLOCK_USE_LIBCOAP | COAP_BLOCK_SINGLE_BODY);
  /* See coap_address(3) */
  coap_address_init(&amp;server);
  server.addr.sa.sa_family = AF_INET;
  server.addr.sin.sin_addr = ip_address;
  server.addr.sin.sin_port = htons(5683);
  session = coap_new_client_session(context, NULL, &amp;server,
                                    COAP_PROTO_DTLS);
  if (!session) {
    coap_free_context(context);
    return NULL;
  }
  /* The context is in session-&gt;context */
  return session;
}</pre> <h2>SEE ALSO</h2>
<p><b>coap_address</b>(3), <b>coap_block</b>(3), <b>coap_context</b>(3), <b>coap_encryption</b>(3), <b>coap_endpoint_server</b>(3), <b>coap_resource</b>(3), <b>coap_session</b>(3) and <b>coap_tls_library</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
