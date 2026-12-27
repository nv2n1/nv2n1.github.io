---
title: "X509_CRL_load_http(3)"
name: "x509_crl_load_http"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_crl_load_http/"
description: "X509_load_http, X509_http_nbio, X509_CRL_load_http, X509_CRL_http_nbio – certificate and CRL loading functions"
---

<p>X509_load_http, X509_http_nbio, X509_CRL_load_http, X509_CRL_http_nbio – certificate and CRL loading functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 X509 *X509_load_http(const char *url, BIO *bio, BIO *rbio, int timeout);
 X509_CRL *X509_CRL_load_http(const char *url, BIO *bio, BIO *rbio, int timeout);</code></pre><p>The following macros have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #define X509_http_nbio(rctx, pcert)
 #define X509_CRL_http_nbio(rctx, pcrl)</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_load_http()</b> and <b>X509_CRL_load_http()</b> loads a certificate or a CRL, respectively, in ASN.1 format using HTTP from the given <b>url</b>.</p>
<p>Maximum size of the HTTP response is 100 kB for certificates and 32 MB for CRLs and hard coded in the functions.</p>
<p>If <b>bio</b> is given and <b>rbio</b> is NULL then this BIO is used instead of an internal one for connecting, writing the request, and reading the response. If both <b>bio</b> and <b>rbio</b> are given (which may be memory BIOs, for instance) then no explicit connection is attempted, <b>bio</b> is used for writing the request, and <b>rbio</b> for reading the response.</p>
<p>If the <b>timeout</b> parameter is &gt; 0 this indicates the maximum number of seconds to wait until the transfer is complete. A value of 0 enables waiting indefinitely, while a value &lt; 0 immediately leads to a timeout condition.</p>
<p><b>X509_http_nbio()</b> and <b>X509_CRL_http_nbio()</b> are macros for backward compatibility that have the same effect as the functions above but with infinite timeout and without the possibility to specify custom BIOs.</p> <h2>RETURN VALUES</h2>
<p>On success the function yield the loaded value, else NULL. Error conditions include connection/transfer timeout, parse errors, etc.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_HTTP_get</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_load_http()</b> and <b>X509_CRL_load_http()</b> were added in OpenSSL 3.0. <b>X509_http_nbio()</b> and <b>X509_CRL_http_nbio()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
