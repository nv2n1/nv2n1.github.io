---
title: "BN_signed_bn2native(3)"
name: "bn_signed_bn2native"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bn_signed_bn2native/"
description: "BN_bn2binpad, BN_signed_bn2bin, BN_bn2bin, BN_bin2bn, BN_signed_bin2bn, BN_bn2lebinpad, BN_signed_bn2lebin, BN_lebin2bn, BN_signed_lebin2bn, BN_bn2nativepad, BN_signed_bn2native, BN_native2bn, BN_signed_native2bn, BN_bn2hex, BN_bn2dec, BN_hex2bn, BN_dec2bn, BN_print, BN_print_fp, BN_bn2mpi, BN_mpi2bn – format conversions"
---

<p>BN_bn2binpad, BN_signed_bn2bin, BN_bn2bin, BN_bin2bn, BN_signed_bin2bn, BN_bn2lebinpad, BN_signed_bn2lebin, BN_lebin2bn, BN_signed_lebin2bn, BN_bn2nativepad, BN_signed_bn2native, BN_native2bn, BN_signed_native2bn, BN_bn2hex, BN_bn2dec, BN_hex2bn, BN_dec2bn, BN_print, BN_print_fp, BN_bn2mpi, BN_mpi2bn - format conversions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bn.h&gt;
 int BN_bn2bin(const BIGNUM *a, unsigned char *to);
 int BN_bn2binpad(const BIGNUM *a, unsigned char *to, int tolen);
 int BN_signed_bn2bin(const BIGNUM *a, unsigned char *to, int tolen);
 BIGNUM *BN_bin2bn(const unsigned char *s, int len, BIGNUM *ret);
 BIGNUM *BN_signed_bin2bn(const unsigned char *s, int len, BIGNUM *ret);
 int BN_bn2lebinpad(const BIGNUM *a, unsigned char *to, int tolen);
 int BN_signed_bn2lebin(const BIGNUM *a, unsigned char *to, int tolen);
 BIGNUM *BN_lebin2bn(const unsigned char *s, int len, BIGNUM *ret);
 BIGNUM *BN_signed_lebin2bn(const unsigned char *s, int len, BIGNUM *ret);
 int BN_bn2nativepad(const BIGNUM *a, unsigned char *to, int tolen);
 int BN_signed_bn2native(const BIGNUM *a, unsigned char *to, int tolen);
 BIGNUM *BN_native2bn(const unsigned char *s, int len, BIGNUM *ret);
 BIGNUM *BN_signed_native2bn(const unsigned char *s, int len, BIGNUM *ret);
 char *BN_bn2hex(const BIGNUM *a);
 char *BN_bn2dec(const BIGNUM *a);
 int BN_hex2bn(BIGNUM **a, const char *str);
 int BN_dec2bn(BIGNUM **a, const char *str);
 int BN_print(BIO *fp, const BIGNUM *a);
 int BN_print_fp(FILE *fp, const BIGNUM *a);
 int BN_bn2mpi(const BIGNUM *a, unsigned char *to);
 BIGNUM *BN_mpi2bn(unsigned char *s, int len, BIGNUM *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>BN_bn2bin()</b> converts the absolute value of <b>a</b> into big-endian form and stores it at <b>to</b>. <b>to</b> must point to BN_num_bytes(<b>a</b>) bytes of memory. <b>a</b> and <b>to</b> <b>MUST NOT</b> be NULL.</p>
<p><b>BN_bn2binpad()</b> also converts the absolute value of <b>a</b> into big-endian form and stores it at <b>to</b>. <b>tolen</b> indicates the length of the output buffer <b>to</b>. The result is padded with zeros if necessary. If <b>tolen</b> is less than BN_num_bytes(<b>a</b>) an error is returned.</p>
<p><b>BN_signed_bn2bin()</b> converts the value of <b>a</b> into big-endian signed 2's complements form and stores it at <b>to</b>. <b>tolen</b> indicates the length of the output buffer <b>to</b>. The result is signed extended (padded with 0x00 for positive numbers or with 0xff for negative numbers) if necessary. If <b>tolen</b> is smaller than the necessary size (which may be &quot;&lt;BN_num_bytes(<b>a</b>) + 1&quot;&gt;), an error is returned.</p>
<p><b>BN_bin2bn()</b> converts the positive integer in big-endian form of length <b>len</b> at <b>s</b> into a <b>BIGNUM</b> and places it in <b>ret</b>. If <b>ret</b> is NULL, a new <b>BIGNUM</b> is created. <b>s</b> <b>MUST NOT</b> be NULL.</p>
<p><b>BN_signed_bin2bn()</b> converts the integer in big-endian signed 2's complement form of length <b>len</b> at <b>s</b> into a <b>BIGNUM</b> and places it in <b>ret</b>. If <b>ret</b> is NULL, a new <b>BIGNUM</b> is created.</p>
<p><b>BN_bn2lebinpad()</b>, <b>BN_signed_bn2lebin()</b> and <b>BN_lebin2bn()</b> are identical to <b>BN_bn2binpad()</b>, <b>BN_signed_bn2bin()</b> and <b>BN_bin2bn()</b> except the buffer is in little-endian format.</p>
<p><b>BN_bn2nativepad()</b>, <b>BN_signed_bn2native()</b> and <b>BN_native2bn()</b> are identical to <b>BN_bn2binpad()</b>, <b>BN_signed_bn2bin()</b> and <b>BN_bin2bn()</b> except the buffer is in native format, i.e. most significant byte first on big-endian platforms, and least significant byte first on little-endian platforms.</p>
<p><b>BN_bn2hex()</b> and <b>BN_bn2dec()</b> return printable strings containing the hexadecimal and decimal encoding of <b>a</b> respectively. For negative numbers, the string is prefaced with a leading '-'. The string must be freed later using <b>OPENSSL_free()</b>.</p>
<p><b>BN_hex2bn()</b> takes as many characters as possible from the string <b>str</b>, including the leading character '-' which means negative, to form a valid hexadecimal number representation and converts them to a <b>BIGNUM</b> and stores it in **<b>a</b>. If *<b>a</b> is NULL, a new <b>BIGNUM</b> is created. If <b>a</b> is NULL, it only computes the length of valid representation. A &quot;negative zero&quot; is converted to zero. <b>BN_dec2bn()</b> is the same using the decimal system.</p>
<p><b>BN_print()</b> and <b>BN_print_fp()</b> write the hexadecimal encoding of <b>a</b>, with a leading '-' for negative numbers, to the <b>BIO</b> or <b>FILE</b> <b>fp</b>.</p>
<p><b>BN_bn2mpi()</b> and <b>BN_mpi2bn()</b> convert <b>BIGNUM</b>s from and to a format that consists of the number's length in bytes represented as a 4-byte big-endian number, and the number itself in big-endian format, where the most significant bit signals a negative number (the representation of numbers with the MSB set is prefixed with null byte).</p>
<p><b>BN_bn2mpi()</b> stores the representation of <b>a</b> at <b>to</b>, where <b>to</b> must be large enough to hold the result. The size can be determined by calling BN_bn2mpi(<b>a</b>, NULL).</p>
<p><b>BN_mpi2bn()</b> converts the <b>len</b> bytes long representation at <b>s</b> to a <b>BIGNUM</b> and stores it at <b>ret</b>, or in a newly allocated <b>BIGNUM</b> if <b>ret</b> is NULL.</p> <h2>RETURN VALUES</h2>
<p><b>BN_bn2bin()</b> returns the length of the big-endian number placed at <b>to</b>. <b>BN_bin2bn()</b> returns the <b>BIGNUM</b>, NULL on error.</p>
<p><b>BN_bn2binpad()</b>, <b>BN_signed_bn2bin()</b>, <b>BN_bn2lebinpad()</b>, <b>BN_signed_bn2lebin()</b>, <b>BN_bn2nativepad()</b>, and_signed <b>BN_bn2native()</b> return the number of bytes written or -1 if the supplied buffer is too small.</p>
<p><b>BN_bn2hex()</b> and <b>BN_bn2dec()</b> return a NUL-terminated string, or NULL on error. <b>BN_hex2bn()</b> and <b>BN_dec2bn()</b> return the number of characters used in parsing, or 0 on error, in which case no new <b>BIGNUM</b> will be created.</p>
<p><b>BN_print_fp()</b> and <b>BN_print()</b> return 1 on success, 0 on write errors.</p>
<p><b>BN_bn2mpi()</b> returns the length of the representation. <b>BN_mpi2bn()</b> returns the <b>BIGNUM</b>, and NULL on error.</p>
<p>The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>BN_zero</b>(3), <b>ASN1_INTEGER_to_BN</b>(3), <b>BN_num_bytes</b>(3)</p> <h2>HISTORY</h2>
<p>The functions <b>BN_signed_bin2bn()</b>, <b>BN_signed_bn2bin()</b>, <b>BN_signed_lebin2bn()</b>, <b>BN_signed_bn2lebin()</b>, <b>BN_signed_native2bn()</b>, <b>BN_signed_bn2native()</b> were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
