---
title: "coap_context_set_keepalive(3)"
name: "coap_context_set_keepalive"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_context_set_keepalive/"
description: "coap_keepalive, coap_context_set_keepalive – Work with CoAP keepalive"
---

<p>coap_keepalive, coap_context_set_keepalive – Work with CoAP keepalive</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_context_set_keepalive(coap_context_t *context, unsigned int seconds);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>There may be a requirement to send out keepalive traffic when the CoAP session is idle (no packets have been sent or received for a specified period) to keep, say, an interim NAT device &quot;warm&quot; with the NAT translation state, or to periodically check whether the device at the other end of the session has &quot;gone away&quot;.</p>
<p>For UDP/DTLS, this is done with the confirmable CoAP (0.00) Ping packet, which solicits a CoAP RST response. For TCP/TLS, this is done with CoAP (7.02) Ping packet, which solicits a CoAP (7.03) Pong response, all handled by libcoap.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_context_set_keepalive()</b></p>
<p>The <b>coap_context_set_keepalive</b>() function needs to be called to update the <i>context</i> with the keepalive for idle traffic timeout of <i>seconds</i>. If <i>seconds</i> is set to 0 (the default), then the sending of keepalives is disabled. Any sessions created from this <i>context</i> will use the same <i>seconds</i> value to determine whether a keepalive &quot;ping&quot; is to be sent out or not.</p>
<p>Applications can track the usage of the receipt of &quot;pings&quot; and receipt of &quot;responses&quot; by defining the respective handlers to use by using <b>coap_register_ping_handler</b>() and <b>coap_register_pong_handler</b>().</p>
<p>If the keepalive fails to solicit a response, then this can be tracked by defining the handler to use by using <b>coap_register_event_handler</b>() which will be called with a reason of COAP_EVENT_KEEPALIVE_FAILURE.</p>
<p><b>NOTE:</b> As this may be used to keep an interim NAT device &quot;warm&quot;, the exponentially increasing retransmit times for CON requests is limited to <i>seconds</i>, but the retransmit counter is not affected. Unless needed, <i>seconds</i> shold not be set to less than 30.</p> <h2>SEE ALSO</h2>
<p><b>coap_handler</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
