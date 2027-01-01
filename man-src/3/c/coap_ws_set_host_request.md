---
title: "coap_ws_set_host_request(3)"
name: "coap_ws_set_host_request"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_ws_set_host_request/"
description: "coap_websockets, coap_ws_set_host_request – Work with CoAP WebSockets"
---

<p>coap_websockets, coap_ws_set_host_request – Work with CoAP WebSockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_ws_set_host_request(coap_session_t *session, coap_str_const_t *ws_host);</code></pre><h2>DESCRIPTION</h2>
<p>This man page describes the additional libcoap functions that are available for working with the optional WebSockets support.</p>
<p>CoAP Servers can be set up to listen for incoming WebSockets requests, and CoAP Clients can initiate WebSockets requests using the CoAP schemes coap_ws:// and coaps+ws://.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_ws_set_host_request()</b></p>
<p>The <b>coap_ws_set_host_request</b>() function is used to set <i>ws_host</i> as the HTTP Host: for the <i>session</i> in a WebSockets request.</p> <h2>RETURN VALUES</h2>
<p><b>coap_ws_set_host_request</b>() returns 1 if successful, else 0 if a failure.</p> <h2>SEE ALSO</h2>
<p><b>coap_supported</b>(3) and <b>coap_uri</b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
