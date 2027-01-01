---
title: "coap_session_set_non_receive_timeout(3)"
name: "coap_session_set_non_receive_timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_session_set_non_receive_timeout/"
description: "coap_session_set_non_receive_timeout – Work with CoAP packet transmissions"
---

<p>coap_recovery, coap_session_set_ack_random_factor, coap_session_get_ack_random_factor, coap_session_set_ack_timeout, coap_session_get_ack_timeout, coap_session_set_default_leisure, coap_session_get_default_leisure, coap_session_set_max_payloads, coap_session_get_max_payloads, coap_session_set_max_retransmit, coap_session_get_max_retransmit, coap_session_set_non_max_retransmit, coap_session_get_non_max_retransmit, coap_session_set_non_receive_timeout, coap_session_get_non_receive_timeout, coap_session_set_non_timeout, coap_session_get_non_timeout, coap_session_set_nstart, coap_session_get_nstart, coap_session_set_probing_rate, coap_session_get_probing_rate, coap_debug_set_packet_loss - Work with CoAP packet transmissions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_session_set_ack_random_factor(coap_session_t *session, coap_fixed_point_t value);
coap_fixed_point_t coap_session_get_ack_random_factor( const coap_session_t *session);
void coap_session_set_ack_timeout(coap_session_t *session, coap_fixed_point_t value);
coap_fixed_point_t coap_session_get_ack_timeout( const coap_session_t *session);
void coap_session_set_default_leisure(coap_session_t *session, coap_fixed_point_t value);
coap_fixed_point_t coap_session_get_default_leisure( const coap_session_t *session);
void coap_session_set_max_payloads(coap_session_t *session, uint16_t value);
uint16_t coap_session_get_max_payloads(const coap_session_t *session);
void coap_session_set_max_retransmit(coap_session_t *session, uint16_t value);
uint16_t coap_session_get_max_retransmit(const coap_session_t *session);
void coap_session_set_non_max_retransmit(coap_session_t *session, uint16_t value);
uint16_t coap_session_get_non_max_retransmit(const coap_session_t *session);
void coap_session_set_non_receive_timeout(coap_session_t *session, coap_fixed_point_t value);
coap_fixed_point_t coap_session_get_non_receive_timeout( const coap_session_t *session);
void coap_session_set_non_timeout(coap_session_t *session, coap_fixed_point_t value);
coap_fixed_point_t coap_session_get_non_timeout( const coap_session_t *session);
void coap_session_set_nstart(coap_session_t *session, uint16_t value);
uint16_t coap_session_get_nstart(const coap_session_t *session);
void coap_session_set_probing_rate(coap_session_t *session, uint32_t value);
uint32_t coap_session_get_probing_rate(const coap_session_t *session);
int coap_debug_set_packet_loss(const char *loss_level);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>There is CoAP Confirmable message transmission recovery as defined in RFC7252, as well CoAP Non-Confirmable split into blocks message transmission recovery support as defined in RFC9177.</p>
<p>For CoAP Confirmable messages, it is possible to define the retry counts, repeat rate etc. for error recovery. Further information can be found in &quot;RFC7272 4.2. Messages Transmitted Reliably&quot;, with the default values defined in &quot;RFC7272 4.8. Transmission Parameters&quot;.</p>
<p>It is not recommended that the suggested default setting are changed, but there may be some special requirements that need different values and the consequences of changing these values is fully understood.</p>
<p>Some of the parameters or return values are in fixed point format as defined by the coap_fixed_point_t structure as below</p>
 <pre>typedef struct coap_fixed_point_t {
  uint16_t integer_part;    /* Integer part of fixed point variable */
  uint16_t fractional_part; /* Fractional part of fixed point variable
                               1/1000 (3 points) precision */
} coap_fixed_point_t;</pre> <p>The CoAP Confirmable message retry rules are (with the default values to compute the time)</p>
 <pre>1st retransmit after 1 * ack_timeout * ack_random factor (3 seconds)
2nd retransmit after 2 * ack_timeout * ack_random factor (6 seconds)
3rd retransmit after 3 * ack_timeout * ack_random factor (12 seconds)
4th retransmit after 4 * ack_timeout * ack_random factor (24 seconds)
5th retransmit after 5 * ack_timeout * ack_random factor (48 seconds)
As max_retransmit (by default) is 4, then the 5th retransmit does not get sent,
but at that point COAP_NACK_TOO_MANY_RETRIES gets raised in the nack_handler
(if defined). Note that the sum of the seconds is 93 matching
&quot;https://rfc-editor.org/rfc/rfc7252#section-4.8.2[RFC7252 4.8.2.
MAX_TRANSMIT_WAIT]&quot;.</pre> <p>It should be noted that these retries are separate from the DTLS or TLS encrypted session setup retry timeouts. For DTLS, the initial requesting packet will get sent max_retransmit times before reporting failure. For TLS the initial TCP connection will timeout before reporting failure.</p>
<p>For CoAP Non-Confirmable messages with RFC9177 enabled at both ends of a session, it is possible to define the retry counts etc. for data recovery. Further information can be found in &quot;RFC9177 7.2. Non-confirmable (NON)&quot;.</p>
<p>It is also possible to set up packet losses, for both confirmable, and non-confirmable messages. This can be used for stress testing packet transmission recovery as well as application handling of lossy networks.</p> <h2>FUNCTIONS</h2>
<p>The following functions reflect the RFC7252 and RFC9177 uppercase names in lowercase following the coap_session_set_ or coap_session_get_ function prefix.</p>
<p><b>Function: coap_session_set_ack_random_factor()</b></p>
<p>The <b>coap_session_set_ack_random_factor</b>() function updates the <i>session</i> ack random wait factor, used to randomize re-transmissions, with the new <i>value</i>. The default value is 1.5 (RFC7252).</p>
<p><b>Function: coap_session_get_ack_random_factor()</b></p>
<p>The <b>coap_session_get_ack_random_factor</b>() function returns the current <i>session</i> ack random wait factor (RFC7252).</p>
<p><b>Function: coap_session_set_ack_timeout()</b></p>
<p>The <b>coap_session_set_ack_timeout</b>() function updates the <i>session</i> initial ack or response timeout with the new <i>value</i>. The default value is 2.0 (RFC7252).</p>
<p><b>Function: coap_session_get_ack_timeout()</b></p>
<p>The <b>coap_session_get_ack_timeout</b>() function returns the current <i>session</i> initial ack or response timeout (RFC7252).</p>
<p><b>Function: coap_session_set_default_leisure()</b></p>
<p>The <b>coap_session_set_default_leisure</b>() function updates the <i>session</i> default leisure time with the new <i>value</i>. The default value is 5.0 (RFC7252).</p>
<p><b>Function: coap_session_get_default_leisure()</b></p>
<p>The <b>coap_session_get_default_leisure</b>() function returns the current <i>session</i> default leisure time (RFC7252).</p>
<p><b>Function: coap_session_set_max_payloads()</b></p>
<p>The <b>coap_session_set_max_payloads</b>() function updates the <i>session</i> maximum payloads count with the new <i>value</i>. The default value is 10 (RFC9177).</p>
<p><b>NOTE:</b> Both ends of the session must have the same maximum payloads value to minimize any recovery times.</p>
<p><b>Function: coap_session_get_max_payloads()</b></p>
<p>The <b>coap_session_get_max_payloads</b>() function returns the current <i>session</i> maximum payloads count (RFC9177).</p>
<p><b>Function: coap_session_set_max_retransmit()</b></p>
<p>The <b>coap_session_set_max_retransmit</b>() function updates the <i>session</i> maximum retransmit count with the new <i>value</i>. The default value is 4 (RFC7252).</p>
<p><b>Function: coap_session_get_max_retransmit()</b></p>
<p>The <b>coap_session_get_max_retransmit</b>() function returns the current <i>session</i> maximum retransmit count (RFC7252).</p>
<p><b>Function: coap_session_set_non_max_retransmit()</b></p>
<p>The <b>coap_session_set_non_max_retransmit</b>() function updates the <i>session</i> maximum non retransmit count with the new <i>value</i>. The default value is 4 (RFC9177).</p>
<p><b>Function: coap_session_get_non_max_retransmit()</b></p>
<p>The <b>coap_session_get_non_max_retransmit</b>() function returns the current <i>session</i> maximum non retransmit count (RFC9177).</p>
<p><b>Function: coap_session_set_non_receive_timeout()</b></p>
<p>The <b>coap_session_set_non_receive_timeout</b>() function updates the <i>session</i> non receive timeout with the new <i>value</i>. The default value is 4.0 (RFC9177).</p>
<p><b>Function: coap_session_get_non_receive_timeout()</b></p>
<p>The <b>coap_session_get_non_receive_timeout</b>() function returns the current <i>session</i> non receive timeout (RFC9177).</p>
<p><b>Function: coap_session_set_non_timeout()</b></p>
<p>The <b>coap_session_set_non_timeout</b>() function updates the <i>session</i> non timeout with the new <i>value</i>. The default value is 2.0 (RFC9177).</p>
<p><b>Function: coap_session_get_non_timeout()</b></p>
<p>The <b>coap_session_get_non_timeout</b>() function returns the current <i>session</i> non timeout (RFC9177).</p>
<p><b>Function: coap_session_set_nstart()</b></p>
<p>The <b>coap_session_set_nstart</b>() function updates the <i>session</i> nstart with the new <i>value</i>. The default value is 1 (RFC7252).</p>
<p><b>Function: coap_session_set_probing_rate()</b></p>
<p>The <b>coap_session_get_nstart</b>() function returns the current <i>session</i> nstart value (RFC7252).</p>
<p><b>Function: coap_session_set_probing_rate()</b></p>
<p>The <b>coap_session_set_probing_rate</b>() function updates the <i>session</i> probing rate with the new <i>value</i>. The default value is 1 byte per second (RFC7252).</p>
<p><b>Function: coap_session_get_probing_rate()</b></p>
<p>The <b>coap_session_get_probing_rate</b>() function returns the current <i>session</i> probing rate value (RFC7252).</p>
<p><b>Function: coap_debug_set_packet_loss()</b></p>
<p>The <b>coap_debug_set_packet_loss</b>() function is uses to set the packet loss levels as defined in <i>loss_level</i>. <i>loss_level</i> can be set as a percentage from &quot;0%&quot; to &quot;100%&quot;. Alternatively, it is possible to specify which packets of a packet sequence are dropped. A definition of &quot;1,5-9,11-20,101&quot; means that packets 1, 5 through 9, 11 through 20 and 101 will get dropped. A maximum of 10 different packet sets is supported. The packet count is reset to 0 when <b>coap_debug_set_packet_loss</b>() is called. To remove any packet losses, set the <i>loss_level</i> to &quot;0%&quot;.</p> <h2>RETURN VALUES</h2>
<p><b>coap_session_get_ack_random_factor</b>(), <b>coap_session_get_ack_timeout</b>(), <b>coap_session_get_default_leisure</b>(), <b>coap_session_get_max_payloads</b>(), <b>coap_session_get_max_retransmit</b>(), <b>coap_session_get_non_max_retransmit</b>(), <b>coap_session_get_non_receive_timeout</b>(), <b>coap_session_get_non_timeout</b>(), <b>coap_session_get_nstart</b>() and <b>coap_session_get_probing_rate</b>() return their respective current values.</p>
<p><b>coap_debug_set_packet_loss</b>() returns 0 if <i>loss_level</i> does not parse correctly, otherwise 1 if successful.</p> <h2>TESTING</h2>
<p>The libcoap RFC7252 recovery/re-transmit logic will only work for confirmable requests or if RFC9177 support is enabled for non-confirmable large body transmissions that need to span multiple packets.</p>
<p>To see what is happening (other than by sniffing the network traffic), the logging level needs to be set to COAP_LOG_DEBUG in the client by using <b>coap_set_log_level</b>(COAP_LOG_DEBUG) and <b>coap_dtls_set_log_level</b>(COAP_LOG_DEBUG).</p>
<p>The server can either be stopped, or if packet loss levels are set to 100% by using <b>coap_debug_set_packet_loss</b>(&quot;100%&quot;) when receiving the client requests.</p>
<p><b>NOTE:</b> If the server end of the connection is returning ICMP unreachable packets after being turned off, you will get a debug message of the form &quot;coap_network_read: unreachable&quot;, so libcoap will stop doing the retries. If this is the case, then you need to make use of (on the server) <b>coap_debug_set_packet_loss</b>(&quot;100%&quot;) or put in some packet filtering to drop the packets.</p>
<p>For confirmable transmissions, the client should then restart transmitting the requests based on the ack_timeout, ack_random_factor and max_retransmit values. The client’s nack_handler will get called with COAP_NACK_TOO_MANY_RETRIES when the confirmable request cannot be successfully transmitted.</p>
<p>For non-confirmable block transmissions (RFC9177 enabled), the client should then restart transmitting the missing requests based on the max_payloads, non_timeout, non_receive_timeout, and non_max_retransmit values. The client’s nack_handler will get called with COAP_NACK_TOO_MANY_RETRIES when the non-confirmable large body request cannot be successfully transmitted.</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC9177: Constrained Application Protocol (CoAP) Block-Wise Transfer Options Supporting Robust Transmission&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
