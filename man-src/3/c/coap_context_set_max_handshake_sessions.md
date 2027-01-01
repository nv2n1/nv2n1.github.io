---
title: "coap_context_set_max_handshake_sessions(3)"
name: "coap_context_set_max_handshake_sessions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_context_set_max_handshake_sessions/"
description: "coap_context_set_max_handshake_sessions – Work with CoAP contexts"
---

<p>coap_context, coap_new_context, coap_free_context, coap_context_set_max_idle_sessions, coap_context_get_max_idle_sessions, coap_context_set_max_handshake_sessions, coap_context_get_max_handshake_sessions, coap_context_set_session_timeout, coap_context_get_session_timeout, coap_context_set_csm_timeout_ms, coap_context_get_csm_timeout_ms, coap_context_set_max_token_size, coap_context_set_app_data, coap_context_get_app_data, coap_context_set_cid_tuple_change - Work with CoAP contexts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
coap_context_t *coap_new_context(const coap_address_t *listen_addr);
void coap_free_context(coap_context_t *context);
void coap_context_set_max_idle_sessions(coap_context_t *context, unsigned int max_idle_sessions);
unsigned int coap_context_get_max_idle_sessions( const coap_context_t *context);
void coap_context_set_max_handshake_sessions(coap_context_t *context, unsigned int max_handshake_sessions);
unsigned int coap_context_get_max_handshake_sessions( const coap_context_t *context);
void coap_context_set_session_timeout(coap_context_t *context, unsigned int session_timeout);
unsigned int coap_context_get_session_timeout( const coap_context_t *context);
void coap_context_set_csm_timeout_ms(coap_context_t *context, unsigned int csm_timeout_ms);
unsigned int coap_context_get_csm_timeout_ms(const coap_context_t *context);
void coap_context_set_max_token_size(coap_context_t *context, size_t max_token_size);
void coap_context_set_app_data(coap_context_t *context, void *app_data);
void *coap_context_get_app_data(const coap_context_t *context);
int coap_context_set_cid_tuple_change(coap_context_t *context_context, uint8_t _every);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>This man page focuses on the CoAP Context and how to update or get information from the opaque coap_context_t structure.</p>
<p>The CoAP stack’s global state is stored in a coap_context_t Context object. Resources, Endpoints and Sessions are associated with this context object. There can be more than one coap_context_t object per application, it is up to the application to manage each one accordingly.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_new_context()</b></p>
<p>The <b>coap_new_context</b>() function creates a new Context that is then used to keep all the CoAP Resources, Endpoints and Sessions information. The optional <i>listen_addr</i> parameter, if set for a CoAP server, creates an Endpoint that is added to the <i>context</i> that is listening for un-encrypted traffic on the IP address and port number defined by <i>listen_addr</i>.</p>
<p><b>Function: coap_free_context()</b></p>
<p>The <b>coap_free_context</b>() function must be used to release the CoAP stack <i>context</i>. It clears all entries from the receive queue and send queue and deletes the Resources that have been registered with <i>context</i>, and frees the attached Sessions and Endpoints.</p>
<p><b>WARNING:</b> It is unsafe to call <b>coap_free_context</b>() in an atexit() handler as other libraries may also call atexit() and clear down some CoAP required functionality.</p>
<p><b>WARNING:</b> It is unsafe to call <b>coap_free_context</b>() in any libcoap callback handlers as set up in <b>coap_handler</b>(3).</p>
<p><b>WARNING:</b> In a multi-thread, libcoap thread-safe environment, if other threads are using <i>context</i>, it is not recommended to call <b>coap_free_context</b>() as various libcoap APIs will unexpectedly fail. It is best to clear down those other threads first before calling <b>coap_free_context</b>().</p>
<p><b>Function: coap_context_set_max_idle_sessions()</b></p>
<p>The <b>coap_context_set_max_idle_sessions</b>() function sets the maximum number of idle server sessions to <i>max_idle_sessions</i> for <i>context</i>. If this number is exceeded, the least recently used server session is completely removed. 0 (the initial default) means that the number of idle sessions is not monitored.</p>
<p><b>Function: coap_context_get_max_idle_sessions()</b></p>
<p>The <b>coap_context_get_max_idle_sessions</b>() function returns the maximum number of idle server sessions for <i>context</i>.</p>
<p><b>Function: coap_context_set_max_handshake_sessions()</b></p>
<p>The <b>coap_context_set_max_handshake_sessions</b>() function sets the maximum number of outstanding server sessions in (D)TLS handshake to <i>max_handshake_sessions</i> for <i>context</i>. If this number is exceeded, the least recently used server session in handshake is completely removed. 0 (the default) means that the number of handshakes is not monitored.</p>
<p><b>Function: coap_context_get_max_handshake_sessions()</b></p>
<p>The <b>coap_context_get_max_handshake_sessions</b>() function returns the maximum number of outstanding server sessions in (D)TLS handshake for <i>context</i>.</p>
<p><b>Function: coap_context_set_session_timeout()</b></p>
<p>The <b>coap_context_set_session_timeout</b>() function sets the number of seconds of inactivity to <i>session_timeout</i> for <i>context</i> before an idle server session is removed. 0 (the default) means wait for the default of 300 seconds.</p>
<p><b>Function: coap_context_get_session_timeout()</b></p>
<p>The <b>coap_context_get_session_timeout</b>() function returns the seconds to wait before timing out an idle server session for <i>context</i>.</p>
<p><b>Function: coap_context_set_csm_timeout_ms()</b></p>
<p>The <b>coap_context_set_csm_timeout_ms</b>() function sets the number of milliseconds to wait for a (TCP) CSM negotiation response from the peer to <i>csm_timeout_ms</i> for <i>context</i> before timing out and assuming CoAP server is <i>broken</i>. The default is 1000 milliseconds. The minimum value for <i>csm_timeout_ms</i> is set to 10 milliseconds and the maximum value for <i>csm_timeout_ms</i> is set to 10000 milliseconds.</p>
<p><b>Function: coap_context_get_csm_timeout_ms()</b></p>
<p>The <b>coap_context_get_csm_timeout_ms</b>() function returns the milliseconds to wait for a (TCP) CSM negotiation response from the peer for <i>context</i>,</p>
<p><b>Function: coap_context_set_max_token_size()</b></p>
<p>The <b>coap_context_set_max_token_size</b>() function sets the <i>max_token_size</i> for <i>context</i>. <i>max_token_size</i> must be greater than 8 to indicate support for RFC8974 up to <i>max_token_size</i> bytes, else 8 to disable RFC8974 (if previously set).</p>
<p><b>NOTE:</b> For the client, it will send an initial PDU to test the server supports the requested extended token size as per &quot;RFC8794 Section 2.2.2&quot;</p>
<p><b>Function: coap_context_set_app_data()</b></p>
<p>The <b>coap_context_set_app_data</b>() function is used to define a <i>app_data</i> pointer for the <i>context</i> which can then be retrieved at a later date.</p>
<p><b>Function: coap_context_get_app_data()</b></p>
<p>The <b>coap_context_get_app_data</b>() function is used to retrieve the app_data pointer previously defined by <b>coap_context_set_app_data</b>().</p>
<p><b>Function: coap_context_set_cid_tuple_change()</b></p>
<p>The <b>coap_context_set_cid_tuple_change</b>() function is used to define to a client to force the client’s port to change <i>every</i> packets sent, providing the ability to test a CID (RFC9146) enabled server. Only supported by DTLS libraries that support CID.</p> <h2>RETURN VALUES</h2>
<p><b>coap_new_context</b>() returns a newly created context or NULL if there is a creation failure.</p>
<p><b>coap_context_get_max_idle_sessions</b>() returns the maximum number of idle server sessions.</p>
<p><b>coap_context_get_max_handshake_sessions</b>() returns the maximum number of outstanding server sessions in (D)TLS handshake.</p>
<p><b>coap_context_get_session_timeout</b>() returns the seconds to wait before timing out an idle server session.</p>
<p><b>coap_context_get_csm_timeout_ms</b>() returns the milliseconds to wait for a (TCP) CSM negotiation response from the peer.</p>
<p><b>coap_context_get_app_data</b>() returns a previously defined pointer.</p>
<p><b>coap_context_set_cid_tuple_change</b>() returns 1 on success, else 0;</p> <h2>SEE ALSO</h2>
<p><b>coap_session</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8974: Extended Tokens and Stateless Clients in the Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
