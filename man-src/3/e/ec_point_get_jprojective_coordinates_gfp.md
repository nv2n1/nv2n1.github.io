---
title: "EC_POINT_get_Jprojective_coordinates_GFp(3)"
name: "ec_point_get_jprojective_coordinates_gfp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_point_get_jprojective_coordinates_gfp/"
description: "EC_POINT_set_Jprojective_coordinates_GFp, EC_POINT_point2buf, EC_POINT_new, EC_POINT_free, EC_POINT_clear_free, EC_POINT_copy, EC_POINT_dup, EC_POINT_method_of, EC_POINT_set_to_infinity, EC_POINT_get_Jprojective_coordinates_GFp, EC_POINT_set_affine_coordinates, EC_POINT_get_affine_coordinates, EC_POINT_set_compressed_coordinates, EC_POINT_set_affine_coordinates_GFp, EC_POINT_get_affine_coordinates_GFp, EC_POINT_set_compressed_coordinates_GFp, EC_POINT_set_affine_coordinates_GF2m, EC_POINT_get_affine_coordinates_GF2m, EC_POINT_set_compressed_coordinates_GF2m, EC_POINT_point2oct, EC_POINT_oct2point, EC_POINT_point2bn, EC_POINT_bn2point, EC_POINT_point2hex, EC_POINT_hex2point – Functions for creating, destroying and manipulating EC_POINT objects"
---

<p>EC_POINT_set_Jprojective_coordinates_GFp, EC_POINT_point2buf, EC_POINT_new, EC_POINT_free, EC_POINT_clear_free, EC_POINT_copy, EC_POINT_dup, EC_POINT_method_of, EC_POINT_set_to_infinity, EC_POINT_get_Jprojective_coordinates_GFp, EC_POINT_set_affine_coordinates, EC_POINT_get_affine_coordinates, EC_POINT_set_compressed_coordinates, EC_POINT_set_affine_coordinates_GFp, EC_POINT_get_affine_coordinates_GFp, EC_POINT_set_compressed_coordinates_GFp, EC_POINT_set_affine_coordinates_GF2m, EC_POINT_get_affine_coordinates_GF2m, EC_POINT_set_compressed_coordinates_GF2m, EC_POINT_point2oct, EC_POINT_oct2point, EC_POINT_point2bn, EC_POINT_bn2point, EC_POINT_point2hex, EC_POINT_hex2point - Functions for creating, destroying and manipulating EC_POINT objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ec.h&gt;
 EC_POINT *EC_POINT_new(const EC_GROUP *group);
 void EC_POINT_free(EC_POINT *point);
 void EC_POINT_clear_free(EC_POINT *point);
 int EC_POINT_copy(EC_POINT *dst, const EC_POINT *src);
 EC_POINT *EC_POINT_dup(const EC_POINT *src, const EC_GROUP *group);
 int EC_POINT_set_to_infinity(const EC_GROUP *group, EC_POINT *point);
 int EC_POINT_set_affine_coordinates(const EC_GROUP *group, EC_POINT *p,
                                     const BIGNUM *x, const BIGNUM *y,
                                     BN_CTX *ctx);
 int EC_POINT_get_affine_coordinates(const EC_GROUP *group, const EC_POINT *p,
                                     BIGNUM *x, BIGNUM *y, BN_CTX *ctx);
 int EC_POINT_set_compressed_coordinates(const EC_GROUP *group, EC_POINT *p,
                                         const BIGNUM *x, int y_bit,
                                         BN_CTX *ctx);
 size_t EC_POINT_point2oct(const EC_GROUP *group, const EC_POINT *p,
                           point_conversion_form_t form,
                           unsigned char *buf, size_t len, BN_CTX *ctx);
 size_t EC_POINT_point2buf(const EC_GROUP *group, const EC_POINT *point,
                           point_conversion_form_t form,
                           unsigned char **pbuf, BN_CTX *ctx);
 int EC_POINT_oct2point(const EC_GROUP *group, EC_POINT *p,
                        const unsigned char *buf, size_t len, BN_CTX *ctx);
 char *EC_POINT_point2hex(const EC_GROUP *group, const EC_POINT *p,
                          point_conversion_form_t form, BN_CTX *ctx);
 EC_POINT *EC_POINT_hex2point(const EC_GROUP *group, const char *hex,
                              EC_POINT *p, BN_CTX *ctx);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> const EC_METHOD *EC_POINT_method_of(const EC_POINT *point);
 int EC_POINT_set_Jprojective_coordinates_GFp(const EC_GROUP *group,
                                              EC_POINT *p,
                                              const BIGNUM *x, const BIGNUM *y,
                                              const BIGNUM *z, BN_CTX *ctx);
 int EC_POINT_get_Jprojective_coordinates_GFp(const EC_GROUP *group,
                                              const EC_POINT *p,
                                              BIGNUM *x, BIGNUM *y, BIGNUM *z,
                                              BN_CTX *ctx);
 int EC_POINT_set_affine_coordinates_GFp(const EC_GROUP *group, EC_POINT *p,
                                         const BIGNUM *x, const BIGNUM *y,
                                         BN_CTX *ctx);
 int EC_POINT_get_affine_coordinates_GFp(const EC_GROUP *group,
                                         const EC_POINT *p,
                                         BIGNUM *x, BIGNUM *y, BN_CTX *ctx);
 int EC_POINT_set_compressed_coordinates_GFp(const EC_GROUP *group,
                                             EC_POINT *p,
                                             const BIGNUM *x, int y_bit,
                                             BN_CTX *ctx);
 int EC_POINT_set_affine_coordinates_GF2m(const EC_GROUP *group, EC_POINT *p,
                                          const BIGNUM *x, const BIGNUM *y,
                                          BN_CTX *ctx);
 int EC_POINT_get_affine_coordinates_GF2m(const EC_GROUP *group,
                                          const EC_POINT *p,
                                          BIGNUM *x, BIGNUM *y, BN_CTX *ctx);
 int EC_POINT_set_compressed_coordinates_GF2m(const EC_GROUP *group,
                                              EC_POINT *p,
                                              const BIGNUM *x, int y_bit,
                                              BN_CTX *ctx);
 BIGNUM *EC_POINT_point2bn(const EC_GROUP *group, const EC_POINT *p,
                           point_conversion_form_t form, BIGNUM *bn,
                           BN_CTX *ctx);
 EC_POINT *EC_POINT_bn2point(const EC_GROUP *group, const BIGNUM *bn,
                             EC_POINT *p, BN_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>An <b>EC_POINT</b> structure represents a point on a curve. A new point is constructed by calling the function <b>EC_POINT_new()</b> and providing the <b>group</b> object that the point relates to.</p>
<p><b>EC_POINT_free()</b> frees the memory associated with the <b>EC_POINT</b>. if <b>point</b> is NULL nothing is done.</p>
<p><b>EC_POINT_clear_free()</b> destroys any sensitive data held within the EC_POINT and then frees its memory. If <b>point</b> is NULL nothing is done.</p>
<p><b>EC_POINT_copy()</b> copies the point <b>src</b> into <b>dst</b>. Both <b>src</b> and <b>dst</b> must use the same <b>EC_METHOD</b>.</p>
<p><b>EC_POINT_dup()</b> creates a new <b>EC_POINT</b> object and copies the content from <b>src</b> to the newly created <b>EC_POINT</b> object.</p>
<p><b>EC_POINT_method_of()</b> obtains the <b>EC_METHOD</b> associated with <b>point</b>. This function was deprecated in OpenSSL 3.0, since EC_METHOD is no longer a public concept.</p>
<p>A valid point on a curve is the special point at infinity. A point is set to be at infinity by calling <b>EC_POINT_set_to_infinity()</b>.</p>
<p>The affine coordinates for a point describe a point in terms of its x and y position. The function <b>EC_POINT_set_affine_coordinates()</b> sets the <b>x</b> and <b>y</b> coordinates for the point <b>p</b> defined over the curve given in <b>group</b>. The function <b>EC_POINT_get_affine_coordinates()</b> sets <b>x</b> and <b>y</b>, either of which may be NULL, to the corresponding coordinates of <b>p</b>.</p>
<p>The functions <b>EC_POINT_set_affine_coordinates_GFp()</b> and <b>EC_POINT_set_affine_coordinates_GF2m()</b> are synonyms for <b>EC_POINT_set_affine_coordinates()</b>. They are defined for backwards compatibility only and should not be used.</p>
<p>The functions <b>EC_POINT_get_affine_coordinates_GFp()</b> and <b>EC_POINT_get_affine_coordinates_GF2m()</b> are synonyms for <b>EC_POINT_get_affine_coordinates()</b>. They are defined for backwards compatibility only and should not be used.</p>
<p>As well as the affine coordinates, a point can alternatively be described in terms of its Jacobian projective coordinates (for Fp curves only). Jacobian projective coordinates are expressed as three values x, y and z. Working in this coordinate system provides more efficient point multiplication operations. A mapping exists between Jacobian projective coordinates and affine coordinates. A Jacobian projective coordinate (x, y, z) can be written as an affine coordinate as (x/(z^2), y/(z^3)). Conversion to Jacobian projective from affine coordinates is simple. The coordinate (x, y) is mapped to (x, y, 1). Although deprecated in OpenSSL 3.0 and should no longer be used, to set or get the projective coordinates in older versions use <b>EC_POINT_set_Jprojective_coordinates_GFp()</b> and <b>EC_POINT_get_Jprojective_coordinates_GFp()</b> respectively. Modern versions should instead use <b>EC_POINT_set_affine_coordinates()</b> and <b>EC_POINT_get_affine_coordinates()</b>, performing the conversion manually using the above maps in such rare circumstances.</p>
<p>Points can also be described in terms of their compressed coordinates. For a point (x, y), for any given value for x such that the point is on the curve there will only ever be two possible values for y. Therefore, a point can be set using the <b>EC_POINT_set_compressed_coordinates()</b> function where <b>x</b> is the x coordinate and <b>y_bit</b> is a value 0 or 1 to identify which of the two possible values for y should be used.</p>
<p>The functions <b>EC_POINT_set_compressed_coordinates_GFp()</b> and <b>EC_POINT_set_compressed_coordinates_GF2m()</b> are synonyms for <b>EC_POINT_set_compressed_coordinates()</b>. They are defined for backwards compatibility only and should not be used.</p>
<p>In addition <b>EC_POINT</b> can be converted to and from various external representations. The octet form is the binary encoding of the <b>ECPoint</b> structure (as defined in RFC5480 and used in certificates and TLS records): only the content octets are present, the <b>OCTET STRING</b> tag and length are not included. <b>BIGNUM</b> form is the octet form interpreted as a big endian integer converted to a <b>BIGNUM</b> structure. Hexadecimal form is the octet form converted to a NULL terminated character string where each character is one of the printable values 0-9 or A-F (or a-f).</p>
<p>The functions <b>EC_POINT_point2oct()</b>, <b>EC_POINT_oct2point()</b>, <b>EC_POINT_point2bn()</b>, <b>EC_POINT_bn2point()</b>, <b>EC_POINT_point2hex()</b> and <b>EC_POINT_hex2point()</b> convert from and to EC_POINTs for the formats: octet, BIGNUM and hexadecimal respectively.</p>
<p>The function <b>EC_POINT_point2oct()</b> encodes the given curve point <b>p</b> as an octet string into the buffer <b>buf</b> of size <b>len</b>, using the specified conversion form <b>form</b>. The encoding conforms with Sec. 2.3.3 of the SECG SEC 1 (&quot;Elliptic Curve Cryptography&quot;) standard. Similarly the function <b>EC_POINT_oct2point()</b> decodes a curve point into <b>p</b> from the octet string contained in the given buffer <b>buf</b> of size <b>len</b>, conforming to Sec. 2.3.4 of the SECG SEC 1 (&quot;Elliptic Curve Cryptography&quot;) standard.</p>
<p>The functions <b>EC_POINT_point2hex()</b> and <b>EC_POINT_point2bn()</b> convert a point <b>p</b>, respectively, to the hexadecimal or BIGNUM representation of the same encoding of the function <b>EC_POINT_point2oct()</b>. Vice versa, similarly to the function <b>EC_POINT_oct2point()</b>, the functions <b>EC_POINT_hex2point()</b> and <b>EC_POINT_point2bn()</b> decode the hexadecimal or BIGNUM representation into the EC_POINT <b>p</b>.</p>
<p>Notice that, according to the standard, the octet string encoding of the point at infinity for a given curve is fixed to a single octet of value zero and that, vice versa, a single octet of size zero is decoded as the point at infinity.</p>
<p>The function <b>EC_POINT_point2oct()</b> must be supplied with a buffer long enough to store the octet form. The return value provides the number of octets stored. Calling the function with a NULL buffer will not perform the conversion but will still return the required buffer length.</p>
<p>The function <b>EC_POINT_point2buf()</b> allocates a buffer of suitable length and writes an EC_POINT to it in octet format. The allocated buffer is written to <b>*pbuf</b> and its length is returned. The caller must free up the allocated buffer with a call to <b>OPENSSL_free()</b>. Since the allocated buffer value is written to <b>*pbuf</b> the <b>pbuf</b> parameter <b>MUST NOT</b> be <b>NULL</b>.</p>
<p>The function <b>EC_POINT_point2hex()</b> will allocate sufficient memory to store the hexadecimal string. It is the caller's responsibility to free this memory with a subsequent call to <b>OPENSSL_free()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>EC_POINT_new()</b> and <b>EC_POINT_dup()</b> return the newly allocated EC_POINT or NULL on error.</p>
<p>The following functions return 1 on success or 0 on error: <b>EC_POINT_copy()</b>, <b>EC_POINT_set_to_infinity()</b>, <b>EC_POINT_set_Jprojective_coordinates_GFp()</b>, <b>EC_POINT_get_Jprojective_coordinates_GFp()</b>, <b>EC_POINT_set_affine_coordinates_GFp()</b>, <b>EC_POINT_get_affine_coordinates_GFp()</b>, <b>EC_POINT_set_compressed_coordinates_GFp()</b>, <b>EC_POINT_set_affine_coordinates_GF2m()</b>, <b>EC_POINT_get_affine_coordinates_GF2m()</b>, <b>EC_POINT_set_compressed_coordinates_GF2m()</b> and <b>EC_POINT_oct2point()</b>.</p>
<p>EC_POINT_method_of returns the EC_METHOD associated with the supplied EC_POINT.</p>
<p><b>EC_POINT_point2oct()</b> and <b>EC_POINT_point2buf()</b> return the length of the required buffer or 0 on error.</p>
<p><b>EC_POINT_point2bn()</b> returns the pointer to the BIGNUM supplied, or NULL on error.</p>
<p><b>EC_POINT_bn2point()</b> returns the pointer to the EC_POINT supplied, or NULL on error.</p>
<p><b>EC_POINT_point2hex()</b> returns a pointer to the hex string, or NULL on error.</p>
<p><b>EC_POINT_hex2point()</b> returns the pointer to the EC_POINT supplied, or NULL on error.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7), <b>EC_GROUP_new</b>(3), <b>EC_GROUP_copy</b>(3), <b>EC_POINT_add</b>(3), <b>EC_KEY_new</b>(3), <b>EC_GFp_simple_method</b>(3), <b>d2i_ECPKParameters</b>(3)</p> <h2>HISTORY</h2>
<p><b>EC_POINT_method_of()</b>, <b>EC_POINT_set_Jprojective_coordinates_GFp()</b>, <b>EC_POINT_get_Jprojective_coordinates_GFp()</b>, <b>EC_POINT_set_affine_coordinates_GFp()</b>, <b>EC_POINT_get_affine_coordinates_GFp()</b>, <b>EC_POINT_set_compressed_coordinates_GFp()</b>, <b>EC_POINT_set_affine_coordinates_GF2m()</b>, <b>EC_POINT_get_affine_coordinates_GF2m()</b>, <b>EC_POINT_set_compressed_coordinates_GF2m()</b>, <b>EC_POINT_point2bn()</b>, and <b>EC_POINT_bn2point()</b> were deprecated in OpenSSL 3.0.</p>
<p><b>EC_POINT_set_affine_coordinates</b>, <b>EC_POINT_get_affine_coordinates</b>, and <b>EC_POINT_set_compressed_coordinates</b> were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
