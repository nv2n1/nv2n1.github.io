---
title: "EC_METHOD_get_field_type(3)"
name: "ec_method_get_field_type"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_method_get_field_type/"
description: "EC_GFp_simple_method, EC_GFp_mont_method, EC_GFp_nist_method, EC_GFp_nistp224_method, EC_GFp_nistp256_method, EC_GFp_nistp521_method, EC_GF2m_simple_method, EC_METHOD_get_field_type – Functions for obtaining EC_METHOD objects"
---

<p>EC_GFp_simple_method, EC_GFp_mont_method, EC_GFp_nist_method, EC_GFp_nistp224_method, EC_GFp_nistp256_method, EC_GFp_nistp521_method, EC_GF2m_simple_method, EC_METHOD_get_field_type – Functions for obtaining EC_METHOD objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ec.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> const EC_METHOD *EC_GFp_simple_method(void);
 const EC_METHOD *EC_GFp_mont_method(void);
 const EC_METHOD *EC_GFp_nist_method(void);
 const EC_METHOD *EC_GFp_nistp224_method(void);
 const EC_METHOD *EC_GFp_nistp256_method(void);
 const EC_METHOD *EC_GFp_nistp521_method(void);
 const EC_METHOD *EC_GF2m_simple_method(void);
 int EC_METHOD_get_field_type(const EC_METHOD *meth);</code></pre><h2>DESCRIPTION</h2>
<p>All const EC_METHOD *EC_GF* functions were deprecated in OpenSSL 3.0, since EC_METHOD is no longer a public concept.</p>
<p>The Elliptic Curve library provides a number of different implementations through a single common interface. When constructing a curve using EC_GROUP_new (see <b>EC_GROUP_new</b>(3)) an implementation method must be provided. The functions described here all return a const pointer to an <b>EC_METHOD</b> structure that can be passed to EC_GROUP_NEW. It is important that the correct implementation type for the form of curve selected is used.</p>
<p>For F2^m curves there is only one implementation choice, i.e. EC_GF2_simple_method.</p>
<p>For Fp curves the lowest common denominator implementation is the EC_GFp_simple_method implementation. All other implementations are based on this one. EC_GFp_mont_method builds on EC_GFp_simple_method but adds the use of montgomery multiplication (see <b>BN_mod_mul_montgomery</b>(3)). EC_GFp_nist_method offers an implementation optimised for use with NIST recommended curves (NIST curves are available through EC_GROUP_new_by_curve_name as described in <b>EC_GROUP_new</b>(3)).</p>
<p>The functions EC_GFp_nistp224_method, EC_GFp_nistp256_method and EC_GFp_nistp521_method offer 64 bit optimised implementations for the NIST P224, P256 and P521 curves respectively. Note, however, that these implementations are not available on all platforms.</p>
<p><b>EC_METHOD_get_field_type()</b> was deprecated in OpenSSL 3.0. Applications should use <b>EC_GROUP_get_field_type()</b> as a replacement (see <b>EC_GROUP_copy</b>(3)).</p> <h2>RETURN VALUES</h2>
<p>All EC_GFp* functions and EC_GF2m_simple_method always return a const pointer to an EC_METHOD structure.</p>
<p>EC_METHOD_get_field_type returns an integer that identifies the type of field the EC_METHOD structure supports.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>EC_GROUP_new</b>(3), <b>EC_GROUP_copy</b>(3), <b>EC_POINT_new</b>(3), <b>EC_POINT_add</b>(3), <b>EC_KEY_new</b>(3), <b>d2i_ECPKParameters</b>(3), <b>BN_mod_mul_montgomery</b>(3)</p> <h2>HISTORY</h2>
<p><b>EC_GFp_simple_method()</b>, EC_GFp_mont_method(void), <b>EC_GFp_nist_method()</b>, <b>EC_GFp_nistp224_method()</b>, <b>EC_GFp_nistp256_method()</b>, <b>EC_GFp_nistp521_method()</b>, <b>EC_GF2m_simple_method()</b>, and <b>EC_METHOD_get_field_type()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
