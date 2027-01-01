---
title: "coap_observe_persist_is_supported(3)"
name: "coap_observe_persist_is_supported"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_observe_persist_is_supported/"
description: "coap_observe_persist_is_supported – Work with CoAP runtime functionality"
---

<p>coap_supported, coap_af_unix_is_supported, coap_async_is_supported, coap_client_is_supported, coap_dtls_is_supported, coap_dtls_cid_is_supported, coap_dtls_psk_is_supported, coap_dtls_pki_is_supported, coap_dtls_pkcs11_is_supported, coap_dtls_rpk_is_supported, coap_epoll_is_supported, coap_ipv4_is_supported, coap_ipv6_is_supported, coap_observe_persist_is_supported, coap_oscore_is_supported, coap_proxy_is_supported, coap_server_is_supported, coap_tcp_is_supported, coap_threadsafe_is_supported, coap_tls_is_supported, coap_ws_is_supported, coap_wss_is_supported - Work with CoAP runtime functionality</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
int coap_af_unix_is_supported(void);
int coap_async_is_supported(void);
int coap_client_is_supported(void);
int coap_dtls_is_supported(void);
int coap_dtls_cid_is_supported(void);
int coap_dtls_pkcs11_is_supported(void);
int coap_dtls_pki_is_supported(void);
int coap_dtls_psk_is_supported(void);
int coap_dtls_rpk_is_supported(void);
int coap_epoll_is_supported(void);
int coap_ipv4_is_supported(void);
int coap_ipv6_is_supported(void);
int coap_observe_persist_is_supported(void);
int coap_oscore_is_supported(void);
int coap_proxy_is_supported(void);
int coap_server_is_supported(void);
int coap_tcp_is_supported(void);
int coap_threadsafe_is_supported(void);
int coap_tls_is_supported(void);
int coap_ws_is_supported(void);
int coap_wss_is_supported(void);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>These functions are used to determine run-time support in the libcoap library.</p>
<p>libcoap has optional support that can be configured at library compilation time, as well as any underlying (D)TLS may, or may not, have certain functionality.</p>
<p>The optional #include file <b>&lt;coap3/coap_defines.h&gt;</b>, which is created whenever ./configure or cmake is run, has a list of #define that were used when the local libcoap library was built and can be used in applications for determining what support is available.</p>
<p><b>NOTE:</b> If doing cross-compiling, it is unsafe to use <b>&lt;coap3/coap_defines.h&gt;</b> as the list of #define may not be correct.</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_af_unix_is_supported()</b></p>
<p>The <b>coap_af_unix_is_supported</b>() function is used to determine if there is socket type AF_UNIX support, or not, compiled into libcoap.</p>
<p><b>Function: coap_async_is_supported()</b></p>
<p>The <b>coap_async_is_supported</b>() function is used to determine if there is async support, or not, compiled into libcoap.</p>
<p><b>Function: coap_client_is_supported()</b></p>
<p>The <b>coap_client_is_supported</b>() function is used to determine if there is CoAP client support, or not, compiled into libcoap.</p>
<p><b>Function: coap_dtls_is_supported()</b></p>
<p>The <b>coap_dtls_is_supported</b>() function is used to determine if there is DTLS support available with the configured underlying TLS library.</p>
<p><b>Function: coap_dtls_cid_is_supported()</b></p>
<p>The <b>coap_dtls_cid_is_supported</b>() function is used to determine if there is Connection-ID (CID) support available with the configured underlying TLS library.</p>
<p><b>Function: coap_dtls_pkcs11_is_supported()</b></p>
<p>The <b>coap_dtls_pkcs11_is_supported</b>() function is used to determine if there is PKCS11 support available with the configured underlying TLS library.</p>
<p><b>Function: coap_dtls_pki_is_supported()</b></p>
<p>The <b>coap_dtls_pki_is_supported</b>() function is used to determine if there is PKI support available with the configured underlying TLS library.</p>
<p><b>Function: coap_dtls_psk_is_supported()</b></p>
<p>The <b>coap_dtls_psk_is_supported</b>() function is used to determine if there is PSK support available with the configured underlying TLS library.</p>
<p><b>Function: coap_dtls_rpk_is_supported()</b></p>
<p>The <b>coap_dtls_rpk_is_supported</b>() function is used to determine if there is RPK support available with the configured underlying TLS library.</p>
<p><b>Function: coap_epoll_is_supported()</b></p>
<p>The <b>coap_epoll_is_supported</b>() function is used to determine if there is epoll support, or not, compiled into libcoap.</p>
<p><b>Function: coap_ipv4_is_supported()</b></p>
<p>The <b>coap_ipv4_is_supported</b>() function is used to determine if there is IPv4 support, or not, compiled into libcoap.</p>
<p><b>Function: coap_ipv6_is_supported()</b></p>
<p>The <b>coap_ipv6_is_supported</b>() function is used to determine if there is IPv6 support, or not, compiled into libcoap.</p>
<p><b>Function: coap_observe_persist_is_supported()</b></p>
<p>The <b>coap_observe_persist_is_supported</b>() function is used to determine if there is Observe persist support, or not, compiled into libcoap.</p>
<p><b>Function: coap_oscore_is_supported()</b></p>
<p>The <b>coap_oscore_is_supported</b>() function is used to determine if there is oscore support, or not, compiled into libcoap.</p>
<p><b>Function: coap_proxy_is_supported()</b></p>
<p>The <b>coap_proxy_is_supported</b>() function is used to determine if there is proxy code support, or not, compiled into libcoap.</p>
<p><b>Function: coap_server_is_supported()</b></p>
<p>The <b>coap_server_is_supported</b>() function is used to determine if there is CoAP server support, or not, compiled into libcoap.</p>
<p><b>Function: coap_tcp_is_supported()</b></p>
<p>The <b>coap_tcp_is_supported</b>() function is used to determine if there is TCP support, or not, compiled into libcoap.</p>
<p><b>Function: coap_threadsafe_is_supported()</b></p>
<p>The <b>coap_threadsafe_is_supported</b>() function is used to determine if there is thread safe support, or not, compiled into libcoap.</p>
<p><b>Function: coap_tls_is_supported()</b></p>
<p>The <b>coap_tls_is_supported</b>() function is used to determine if there is TLS support available with the configured underlying TLS library.</p>
<p><b>Function: coap_ws_is_supported()</b></p>
<p>The <b>coap_ws_is_supported</b>() function is used to determine if there is WebSockets support, or not, compiled into libcoap.</p>
<p><b>Function: coap_wss_is_supported()</b></p>
<p>The <b>coap_wss_is_supported</b>() function is used to determine if there is Secuere WebSockets support, or not, compiled into libcoap.</p> <h2>RETURN VALUES</h2>
<p><b>coap_af_unix_is_supported</b>(), <b>coap_async_is_supported</b>(), <b>coap_client_is_supported</b>(), <b>coap_dtls_is_supported</b>(), <b>coap_dtls_cid_is_supported</b>(),<b>coap_dtls_pkcs11_is_supported</b>(), <b>coap_dtls_pki_is_supported</b>(), <b>coap_dtls_psk_is_supported</b>(), <b>coap_dtls_rpk_is_supported</b>(), <b>coap_epoll_is_supported</b>(), <b>coap_ipv4_is_supported</b>(), <b>coap_ipv6_is_supported</b>(), <b>coap_observe_persist_is_supported</b>(), <b>coap_oscore_is_supported</b>(), <b>coap_proxy_is_supported</b>(), <b>coap_server_is_supported</b>(), <b>coap_tcp_is_supported</b>(), <b>coap_threadsafe_is_supported</b>(), <b>coap_tls_is_supported</b>(), <b>coap_ws_is_supported</b>() and <b>coap_wss_is_supported</b>() return 0 if there is no support, 1 if support is available.</p> <h2>SEE ALSO</h2>
<p><b>coap_async</b>(3), <b>coap_io</b>(3), <b>coap_locking</b>(3), <b>coap_oscore</b>(3), <b>coap_proxy</b>(3), <b>coap_tls_library</b>(3) and <b>coap_websockets</b>(3).</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>&quot;RFC8323: CoAP (Constrained Application Protocol) over TCP, TLS, and WebSockets&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
