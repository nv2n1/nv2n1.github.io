---
title: "coap_cleanup(3)"
name: "coap_cleanup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coap_cleanup/"
description: "coap_init, coap_startup, coap_cleanup – Work with CoAP initialization"
---

<p>coap_init, coap_startup, coap_cleanup – Work with CoAP initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;coap3/coap.h&gt;
void coap_startup(void);
void coap_cleanup(void);</code></pre><p>For specific (D)TLS library support, link with -lcoap-3-notls, -lcoap-3-gnutls, -lcoap-3-openssl, -lcoap-3-mbedtls, -lcoap-3-wolfssl or -lcoap-3-tinydtls. Otherwise, link with -lcoap-3 to get the default (D)TLS library support.</p><h2>DESCRIPTION</h2>
<p>The CoAP libcoap logic needs to be initialized before there is any use of the libcoap public API. This is done by calling <b>coap_startup</b>().</p> <h2>FUNCTIONS</h2>
<p><b>Function: coap_startup()</b></p>
<p>The <b>coap_startup</b>() function must be called before any other <b>coap_</b>*() functions are called. It is used to initialize things like mutexes, random number gererators, clocks, TLS libraries etc.</p>
<p><b>NOTE:</b> This should be called after any other lower layer is initialized. For example, for LwIP, lwip_init() must be called before <b>coap_startup</b>().</p>
<p><b>NOTE:</b> After the initial call to <b>coap_startup</b>(), subsequent calls are ignored until <b>coap_cleanup</b>() is called.</p>
<p><b>Function: coap_cleanup()</b></p>
<p>The <b>coap_cleanup</b>() function is used to cleanup / free any information set up by the <b>coap_startup</b>() function and should be the last <b>coap_</b>*() function called. The only safe function that can be called after <b>coap_cleanup</b>() is <b>coap_startup</b>() to re-initialize the libcoap logic.</p>
<p><b>NOTE:</b> Calling <b>coap_cleanup</b>() in one thread while continuing to use other <b>coap_</b>*() function calls in a different thread is not supported - even if they are using a different coap_context_t.</p>
<p><b>NOTE:</b> All other libcoap cleanups should called prior to <b>coap_cleanup</b>(), e.g. <b>coap_free_context</b>(3).</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
