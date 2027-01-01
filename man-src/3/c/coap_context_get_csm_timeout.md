---
title: "coap_context_get_csm_timeout(3)"
name: "coap_context_get_csm_timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_context_get_csm_timeout/"
description: "coap_context_get_csm_timeout – Work with CoAP deprecated functions"
---

<p>coap_deprecated, coap_clear_event_handler, coap_context_get_csm_timeout, coap_context_set_csm_timeout, coap_context_set_psk, coap_encode_var_bytes, coap_new_client_session_psk, coap_option_clrb, coap_option_getb, coap_option_setb, coap_read, coap_register_handler, coap_resource_set_dirty, coap_run_once, coap_set_event_handler, coap_write, coap_get_app_data, coap_set_app_data - Work with CoAP deprecated functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_clear_event_handler(coap_context_t *context);
unsigned int coap_context_get_csm_timeout(const coap_context_t *context);
void coap_context_set_csm_timeout(coap_context_t *context, unsigned int csm_timeout);
int coap_context_set_psk(coap_context_t *context, const char *hint, const uint8_t *key, size_t key_len);
int coap_encode_var_bytes(uint8_t *buffer, unsigned int value);
coap_session_t *coap_new_client_session_psk(coap_context_t *context, const coap_address_t *local_if, const coap_address_t *server, coap_proto_t proto, const char *identity, const uint8_t *key, unsigned key_len);
int coap_option_clrb(coap_opt_filter_t *filter, uint16_t type);
int coap_option_getb(coap_opt_filter_t *filter, uint16_t type);
int coap_option_setb(coap_opt_filter_t *filter, uint16_t type);
void coap_read(coap_context_t *context, coap_tick_t now);
void coap_register_handler(coap_resource_t *resource, coap_request_t method, coap_method_handler_t handler);
int coap_resource_set_dirty(coap_resource_t *resource, const coap_string_t *query);
int coap_run_once(coap_context_t *context, uint32_t timeout_ms);
void coap_set_event_handler(coap_context_t *context, coap_event_handler_t handler);
unsigned int coap_write(coap_context_t *context, coap_socket_t *sockets[], unsigned int max_sockets, unsigned int *num_sockets, coap_tick_t now);
void coap_set_app_data(coap_context_t *context, void *app_data);
void *coap_get_app_data(const coap_context_t *context);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>Several of the existing CoAP API functions have been deprecated. These are listed here, along with the functions that should now be used instead.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_clear_event_handler()</b></p>
<p>The <b>coap_clear_event_handler</b>() function is replaced by <b>coap_register_event_handler</b>(3), using NULL for <i>handler</i>.</p>
<p><b>Function: coap_context_get_csm_timeout()</b></p>
<p>The <b>coap_context_get_csm_timeout</b>() function is replaced by <b>coap_context_get_csm_timeout_ms</b>(3) returning milli-secs instead of seconds.</p>
<p><b>Function: coap_context_set_csm_timeout()</b></p>
<p>The <b>coap_context_set_csm_timeout</b>() function is replaced by <b>coap_context_set_csm_timeout_ms</b>(3) by defining milli-secs instead of seconds.</p>
<p><b>Function: coap_context_set_psk()</b></p>
<p>The <b>coap_context_set_psk</b>() function is replaced by <b>coap_context_set_psk2</b>(3) which gives additional PSK configuration capability by the use of the coap_dtls_spsk_t structure.</p>
<p><b>Function: coap_encode_var_bytes()</b></p>
<p>The <b>coap_encode_var_bytes</b>() function is replaced by <b>coap_encode_var_safe</b>(3).</p>
<p><b>Function: coap_new_client_session_psk()</b></p>
<p>The <b>coap_new_client_session_psk</b>() function is replaced by <b>coap_new_client_session_psk2</b>(3) which gives additional PSK configuration capability by the use of the coap_dtls_cpsk_t structure.</p>
<p><b>Function: coap_option_clrb()</b></p>
<p>The <b>coap_option_clrb</b>() function is replaced by <b>coap_option_filter_unset</b>(3).</p>
<p><b>Function: coap_option_getb()</b></p>
<p>The <b>coap_option_getb</b>() function is replaced by <b>coap_option_filter_get</b>(3).</p>
<p><b>Function: coap_option_setb()</b></p>
<p>The <b>coap_option_setb</b>() function is replaced by <b>coap_option_filter_set</b>(3).</p>
<p><b>Function: coap_read()</b></p>
<p>The <b>coap_read</b>() function is replaced by <b>coap_io_do_io</b>(3).</p>
<p><b>Function: coap_register_handler()</b></p>
<p>The <b>coap_register_handler</b>() function is replaced by <b>coap_register_request_handler</b>(3).</p>
<p><b>Function: coap_resource_set_dirty()</b></p>
<p>The <b>coap_resource_set_dirty</b>() function is replaced by <b>coap_resource_notify_observers</b>(3).</p>
<p><b>Function: coap_run_once()</b></p>
<p>The <b>coap_run_once</b>() function is replaced by <b>coap_io_process</b>(3).</p>
<p><b>Function: coap_set_event_handler()</b></p>
<p>The <b>coap_set_event_handler</b>() function is replaced by <b>coap_register_event_handler</b>(3).</p>
<p><b>Function: coap_clear_event_handler()</b></p>
<p>The <b>coap_write</b>() function is replaced by <b>coap_io_prepare_io</b>(3).</p>
<p><b>Function: coap_set_app_data()</b></p>
<p>The <b>coap_set_app_data</b>() function is replaced by <b>coap_context_set_app_data</b>(3).</p>
<p><b>Function: coap_get_app_data()</b></p>
<p>The <b>coap_get_app_data</b>() function is replaced by <b>coap_context_get_app_data</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>coap_context_get_csm_timeout</b>() returns the seconds to wait for a (TCP) CSM negotiation response from the peer.</p>
<p><b>coap_context_set_psk</b>() returns 1 if success, 0 on failure.</p>
<p><b>coap_encode_var_bytes</b>() returns either the length of bytes encoded (which can be 0 when encoding 0) or 0 on failure.</p>
<p><b>coap_new_client_session_psk</b>() returns a new session if success, NULL on failure.</p>
<p><b>coap_option_clrb</b>() returns 1 if bit was set, -1 otherwise.</p>
<p><b>coap_option_getb</b>() returns 1 if bit was set, 0 if not.</p>
<p><b>coap_option_setb</b>() returns 1 if bit was set, -1 otherwise.</p>
<p><b>coap_resource_set_dirty</b>() returns 1 if success, 0 on failure.</p>
<p><b>coap_run_once</b>() returns number of milliseconds spent in function or -1 if there was an error.</p>
<p><b>coap_write</b>() returns the number of milli-seconds that need to be waited before the function should next be called.</p>
<p><b>coap_get_app_data</b>() returns a previously defined pointer.</p> <h2>SEE ALSO</h2>
<p><b>coap_context</b>(3), <b>coap_endpoint_client</b>(3), <b>coap_endpoint_server</b>(3), <b>coap_handler</b>(3), <b>coap_io</b>(3), <b>coap_observe</b>(3), <b>coap_pdu_access</b>(3) and <b>coap_pdu_setup</b>(3).</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
