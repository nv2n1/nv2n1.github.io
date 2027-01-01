---
title: "coap_session_set_type_client(3)"
name: "coap_session_set_type_client"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_session_set_type_client/"
description: "coap_session_set_type_client – Work with CoAP sessions"
---

<p>coap_session, coap_session_reference, coap_session_release, coap_session_disconnected, coap_session_set_type_client, coap_session_set_app_data, coap_session_get_app_data, coap_session_get_addr_local, coap_session_get_addr_mcast, coap_session_get_addr_remote, coap_session_get_context, coap_session_get_ifindex, coap_session_get_proto, coap_session_get_state, coap_session_get_tls, coap_session_get_type, coap_session_get_psk_hint, coap_session_get_psk_key - Work with CoAP sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_session_t *coap_session_reference(coap_session_t *session);
void coap_session_release(coap_session_t *session);
void coap_session_disconnected(coap_session_t *session, coap_nack_reason_t reason);
int coap_session_set_type_client(coap_session_t *session);
void coap_session_set_app_data(coap_session_t *session, void *data);
void *coap_session_get_app_data(const coap_session_t *session);
const coap_address_t *coap_session_get_addr_local( const coap_session_t *session);
const coap_address_t *coap_session_get_addr_mcast( const coap_session_t *session);
const coap_address_t *coap_session_get_addr_remote( const coap_session_t *session);
coap_context_t *coap_session_get_context(const coap_session_t *session);
int coap_session_get_ifindex(const coap_session_t *session);
coap_proto_t coap_session_get_proto(const coap_session_t *session);
coap_session_state_t coap_session_get_state(const coap_session_t *session);
void *coap_session_get_tls(const coap_session_t *session, coap_tls_library_t *tls_lib);
coap_session_type_t coap_session_get_type(const coap_session_t *session);
const coap_bin_const_t *coap_session_get_psk_hint( const coap_session_t *session);
const coap_bin_const_t *coap_session_get_psk_key( const coap_session_t *session);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page focuses on the CoAP Session and how to update or get information from the opaque coap_session_t structure.</p>
<p>A CoAP Session maintains the state of an ongoing connection between a Client and Server which is stored in a coap_session_t Session object. A CoAP session is tracked by local port, CoAP protocol, remote IP address and remote port.</p>
<p>The Session network traffic can be encrypted or un-encrypted if there is an underlying TLS library.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_session_reference()</b></p>
<p>The <b>coap_session_reference</b>() function is used to increment the reference count of the <i>session</i>. Incrementing the reference count by an application means that the library will not inadvertently remove the session when it has finished processing the session.</p>
<p><b>Function: coap_session_release()</b></p>
<p>The <b>coap_session_release</b>() function is be used to decrement the <i>session</i> reference count, which when it gets to 0, will:-</p>
<p>If type Client, free off the session which then clears all entries from the receive queue and send queue. <b>NOTE:</b> All client sessions start off with a reference count of 1.</p>
<p>If type Server, then the <i>session</i> is added to an idle pool ready for subsequent re-use. If the Server <i>session</i> is not used for 5 minutes, then it will get completely freed off. <b>NOTE:</b> Unless the application increments the reference count, this is the case for all type server sessions as they start with a reference count of 0.</p>
<p><b>Function: coap_session_disconnected()</b></p>
<p>The <b>coap_session_disconnected</b>() function is used to force the closure of a <i>session</i> for the reason <i>reason</i>. It will cause any outstanding traffic to get dropped.</p>
<p><b>Function: coap_session_set_type_client()</b></p>
<p>The <b>coap_session_set_type_client</b>() function is used to convert the <i>session</i> from a session endpoint type of Server to Client. This typically is used in a Call-Home type environment where the roles have to change following the establishment of a session. The reference count is incremented by 1 so that the now type Client <i>session</i> does not expire until a <b>coap_session_release</b>() is done. <b>NOTE:</b> This function will fail for a DTLS server type session if done before the ClientHello is seen.</p>
<p><b>Function: coap_session_set_app_data()</b></p>
<p>The <b>coap_session_set_app_data</b>() function is used to define a <i>data</i> pointer for the <i>session</i> which can then be retrieved at a later date.</p>
<p><b>Function: coap_session_get_app_data()</b></p>
<p>The <b>coap_session_get_app_data</b>() function is used to retrieve the data pointer previously defined by <b>coap_session_set_app_data</b>().</p>
<p><b>Function: coap_session_get_addr_local()</b></p>
<p>The <b>coap_session_get_addr_local</b>() function is used to get the local IP address and port information from the <i>session</i>.</p>
<p><b>Function: coap_session_get_addr_mcast()</b></p>
<p>The <b>coap_session_get_addr_mcast</b>() function is used to get the remote (peer) multicast IP address and port information from the <i>session</i> if the <i>session</i> was originally set up to send requests to a multicast IP.</p>
<p><b>Function: coap_session_get_addr_remote()</b></p>
<p>The <b>coap_session_get_addr_remote</b>() function is used to get the remote (peer) IP address and port information from the <i>session</i>. If the <i>session</i> was originally set up to send requests to a multicast IP, then the returned IP will be that of the unicast response from a peer. The returned IP will get set back to the multicast IP when the next <b>coap_send</b>(3) is called.</p>
<p><b>Function: coap_session_get_context()</b></p>
<p>The <b>coap_session_get_context</b>() function is used to get the CoAP context associated with the <i>session</i>.</p>
<p><b>Function: coap_session_get_ifindex()</b></p>
<p>The <b>coap_session_get_ifindex</b>() function is used to get the network interface index that the traffic came in over from the <i>session</i>.</p>
 <pre>COAP_PROTO_UDP
COAP_PROTO_DTLS
COAP_PROTO_TCP
COAP_PROTO_TLS
COAP_PROTO_WS
COAP_PROTO_WSS</pre> <p>The <b>coap_session_get_proto</b>() function is used to get the CoAP protocol from the <i>session</i>.</p>
 <pre>COAP_SESSION_STATE_NONE
COAP_SESSION_STATE_CONNECTING
COAP_SESSION_STATE_HANDSHAKE
COAP_SESSION_STATE_CSM
COAP_SESSION_STATE_ESTABLISHED</pre> <p>The <b>coap_session_get_state</b>() function is used to get the current state of the <i>session</i>.</p>
 <pre>OpenSSL:  SSL*
GnuTLS:   gnutls_session_t (implicit *)
Mbed TLS: mbedtls_ssl_context*
wolfSSL:  WOLFSSL*
TinyDTLS: struct dtls_context*</pre> <p>The <b>coap_session_get_tls</b>() function is used to get the pointer to the TLS information from the <i>session</i>. This is TLS library specific. <i>tls_lib</i> is updated with the underlying (D)TLS library type.</p>
 <pre>COAP_SESSION_TYPE_CLIENT
COAP_SESSION_TYPE_SERVER
COAP_SESSION_TYPE_HELLO  /* Negotiating a (D)TLS session */</pre> <p>The <b>coap_session_get_type</b>() function is used to get the session type from the <i>session</i>.</p>
<p>The <b>coap_session_get_psk_hint</b>() function is used to get the current server <i>session</i>'s pre-shared-key identity hint.</p>
<p>The <b>coap_session_get_psk_key</b>() function is used to get the current <i>session</i>'s pre-shared-key key information.</p> <h2>RETURN VALUES</h2>
<p><b>coap_session_reference</b>() returns a pointer to the session.</p>
<p><b>coap_session_set_type_client</b>() returns 1 on success, otherwise 0.</p>
<p><b>coap_session_get_app_data</b>() returns a previously defined pointer.</p>
<p><b>coap_session_get_addr_local</b>() and <b>coap_session_get_addr_remote</b>() return a pointer to the IP address / port or NULL on error.</p>
<p><b>coap_session_get_addr_mcast</b>() returns a pointer to the remote multicast IP address / port or NULL on error or this is not a multicast session.</p>
<p><b>coap_session_get_context</b>() returns a pointer to the current CoAP Context or NULL on error.</p>
<p><b>coap_session_get_ifindex</b>() returns the network interface the traffic last came in over, or -1 on error.</p>
<p><b>coap_session_get_proto</b>() returns the current session’s protocol or 0 on error.</p>
<p><b>coap_session_get_state</b>() returns the current session’s state or 0 on error.</p>
<p><b>coap_session_get_tls</b>() returns a pointer to the current session’s TLS information (TLS library dependent) or NULL if there is none or there is an error.</p>
<p><b>coap_session_get_type</b>() returns the current session’s type or 0 on error.</p>
<p><b>coap_session_get_psk_hint</b>() returns the current server session’s pre-shared-key identity hint, or NULL if not defined.</p>
<p><b>coap_session_get_psk_key</b>() returns the current session’s pre-shared-key key information, or NULL if not defined.</p> <h2>SEE ALSO</h2>
<p><b>coap_context</b>(3), <b>coap_endpoint_client</b>(3) and <b>coap_endpoint_server</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
