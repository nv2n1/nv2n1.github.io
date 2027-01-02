---
title: "coap(7)"
name: "coap"
section: "7"
letter: "c"
url: "/docs/linux/man/7-coap/"
description: "coap – Overview of the libcoap library"
---

<p>coap – Overview of the libcoap library</p> <h2>SYNOPSIS</h2>
<pre><code>Summary of the different libcoap API manual pages.</code></pre><h2>DESCRIPTION</h2>
<p>libcoap is a C implementation of a lightweight application-protocol for devices that are constrained by their resources such as computing power, RF range, memory, bandwidth, or network packet sizes. This protocol, CoAP, is standardized by the IETF as RFC7252. For further information related to CoAP, see http://coap.technology.</p>
<p>Documentation for the specific library calls with examples can be found in the man pages referred to in SEE ALSO.</p>
<p>Further information can be found in the include header files with example code provided in the examples directory.</p>
<p><b>NOTE:</b> This documentation is a work in progress. Any missing information can be found in the include header files along with example code provided in the examples directory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-coap_address/">coap_address</a></b>(3), <b><a href="/docs/linux/man/3-coap_async/">coap_async</a></b>(3), <b><a href="/docs/linux/man/3-coap_attribute/">coap_attribute</a></b>(3), <b><a href="/docs/linux/man/3-coap_block/">coap_block</a></b>(3), <b><a href="/docs/linux/man/3-coap_cache/">coap_cache</a></b>(3), <b><a href="/docs/linux/man/3-coap_context/">coap_context</a></b>(3), <b><a href="/docs/linux/man/3-coap_deprecated/">coap_deprecated</a></b>(3), <b><a href="/docs/linux/man/3-coap_encryption/">coap_encryption</a></b>(3), <b><a href="/docs/linux/man/3-coap_endpoint_client/">coap_endpoint_client</a></b>(3), <b><a href="/docs/linux/man/3-coap_endpoint_server/">coap_endpoint_server</a></b>(3), <b><a href="/docs/linux/man/3-coap_handler/">coap_handler</a></b>(3), <b>coap_init</b>(), <b><a href="/docs/linux/man/3-coap_io/">coap_io</a></b>(3), <b><a href="/docs/linux/man/3-coap_keepalive/">coap_keepalive</a></b>(3), <b><a href="/docs/linux/man/3-coap_locking/">coap_locking</a></b>(3), <b><a href="/docs/linux/man/3-coap_logging/">coap_logging</a></b>(3), <b><a href="/docs/linux/man/3-coap_lwip/">coap_lwip</a></b>(3), <b><a href="/docs/linux/man/3-coap_observe/">coap_observe</a></b>(3), <b><a href="/docs/linux/man/3-coap_oscore/">coap_oscore</a></b>(3), <b><a href="/docs/linux/man/3-coap_pdu_access/">coap_pdu_access</a></b>(3), <b><a href="/docs/linux/man/3-coap_pdu_setup/">coap_pdu_setup</a></b>(3), <b><a href="/docs/linux/man/3-coap_persist/">coap_persist</a></b>(3), <b><a href="/docs/linux/man/3-coap_recovery/">coap_recovery</a></b>(3), <b><a href="/docs/linux/man/3-coap_resource/">coap_resource</a></b>(3), <b><a href="/docs/linux/man/3-coap_session/">coap_session</a></b>(3), <b><a href="/docs/linux/man/3-coap_string/">coap_string</a></b>(3), <b><a href="/docs/linux/man/3-coap_tls_library/">coap_tls_library</a></b>(3), <b><a href="/docs/linux/man/3-coap_uri/">coap_uri</a></b>(3) and <b><a href="/docs/linux/man/3-coap_websockets/">coap_websockets</a></b>(3)</p>
<p>For example executables, see <b>coap-client</b>(5), <b>coap-rd</b>(5) and <b>coap-server</b>(5)</p>
<p>For OSCORE configuration, see <b>coap-oscore-conf</b>(5)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7390: Group Communication for the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7641: Observing Resources in the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7959: Block-Wise Transfers in the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC7967: Constrained Application Protocol (CoAP) Option for No Server Response&quot;</p>
<p>&quot;RFC8132: PATCH and FETCH Methods for the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>&quot;RFC8516: &quot;Too Many Requests&quot; Response Code for the Constrained Application Protocol&quot;</p>
<p>&quot;RFC8613: Object Security for Constrained RESTful Environments (OSCORE)&quot;</p>
<p>&quot;RFC8768: Constrained Application Protocol (CoAP) Hop-Limit Option&quot;</p>
<p>&quot;RFC8974: Extended Tokens and Stateless Clients in the Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC9175: CoAP: Echo, Request-Tag, and Token Processing&quot;</p>
<p>&quot;RFC9177: Constrained Application Protocol (CoAP) Block-Wise Transfer Options Supporting Robust Transmission&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
