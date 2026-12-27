---
title: "SRP_Calc_client_key_ex(3)"
name: "srp_calc_client_key_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-srp_calc_client_key_ex/"
description: "SRP_Calc_server_key, SRP_Calc_A, SRP_Calc_B_ex, SRP_Calc_B, SRP_Calc_u_ex, SRP_Calc_u, SRP_Calc_x_ex, SRP_Calc_x, SRP_Calc_client_key_ex, SRP_Calc_client_key – SRP authentication primitives"
---

<p>SRP_Calc_server_key, SRP_Calc_A, SRP_Calc_B_ex, SRP_Calc_B, SRP_Calc_u_ex, SRP_Calc_u, SRP_Calc_x_ex, SRP_Calc_x, SRP_Calc_client_key_ex, SRP_Calc_client_key – SRP authentication primitives</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/srp.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> /* server side .... */
 BIGNUM *SRP_Calc_server_key(const BIGNUM *A, const BIGNUM *v, const BIGNUM *u,
                             const BIGNUM *b, const BIGNUM *N);
 BIGNUM *SRP_Calc_B_ex(const BIGNUM *b, const BIGNUM *N, const BIGNUM *g,
                       const BIGNUM *v, OSSL_LIB_CTX *libctx, const char *propq);
 BIGNUM *SRP_Calc_B(const BIGNUM *b, const BIGNUM *N, const BIGNUM *g,
                   const BIGNUM *v);
 BIGNUM *SRP_Calc_u_ex(const BIGNUM *A, const BIGNUM *B, const BIGNUM *N,
                       OSSL_LIB_CTX *libctx, const char *propq);
 BIGNUM *SRP_Calc_u(const BIGNUM *A, const BIGNUM *B, const BIGNUM *N);
 /* client side .... */
 BIGNUM *SRP_Calc_client_key_ex(const BIGNUM *N, const BIGNUM *B, const BIGNUM *g,
                             const BIGNUM *x, const BIGNUM *a, const BIGNUM *u,
                             OSSL_LIB_CTX *libctx, const char *propq);
 BIGNUM *SRP_Calc_client_key(const BIGNUM *N, const BIGNUM *B, const BIGNUM *g,
                             const BIGNUM *x, const BIGNUM *a, const BIGNUM *u);
 BIGNUM *SRP_Calc_x_ex(const BIGNUM *s, const char *user, const char *pass,
                       OSSL_LIB_CTX *libctx, const char *propq);
 BIGNUM *SRP_Calc_x(const BIGNUM *s, const char *user, const char *pass);
 BIGNUM *SRP_Calc_A(const BIGNUM *a, const BIGNUM *N, const BIGNUM *g);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. There are no available replacement functions at this time.</p>
<p>The SRP functions described on this page are used to calculate various parameters and keys used by SRP as defined in RFC2945. The server key and <i>B</i> and <i>u</i> parameters are used on the server side and are calculated via <b>SRP_Calc_server_key()</b>, <b>SRP_Calc_B_ex()</b>, <b>SRP_Calc_B()</b>, <b>SRP_Calc_u_ex()</b> and <b>SRP_Calc_u()</b>. The client key and <b>x</b> and <b>A</b> parameters are used on the client side and are calculated via the functions <b>SRP_Calc_client_key_ex()</b>, <b>SRP_Calc_client_key()</b>, <b>SRP_Calc_x_ex()</b>, <b>SRP_Calc_x()</b> and <b>SRP_Calc_A()</b>. See RFC2945 for a detailed description of their usage and the meaning of the various BIGNUM parameters to these functions.</p>
<p>Most of these functions come in two forms. Those that take a <i>libctx</i> and <i>propq</i> parameter, and those that don't. Any cryptogrpahic functions that are fetched and used during the calculation use the provided <i>libctx</i> and <i>propq</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for more details. The variants that do not take a <i>libctx</i> and <i>propq</i> parameter use the default library context and property query string. The <b>SRP_Calc_server_key()</b> and <b>SRP_Calc_A()</b> functions do not have a form that takes <i>libctx</i> or <i>propq</i> parameters because they do not need to fetch any cryptographic algorithms.</p> <h2>RETURN VALUES</h2>
<p>All these functions return the calculated key or parameter, or NULL on error.</p> <h2>SEE ALSO</h2>
<p><b>openssl-srp</b>(1), <b>SRP_VBASE_new</b>(3), <b>SRP_user_pwd_new</b>(3)</p> <h2>HISTORY</h2>
<p>SRP_Calc_B_ex, SRP_Calc_u_ex, SRP_Calc_client_key_ex and SRP_Calc_x_ex were introduced in OpenSSL 3.0.</p>
<p>All of the other functions were added in OpenSSL 1.0.1.</p>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
