---
title: "ASN1_BIT_STRING_get_length(3)"
name: "asn1_bit_string_get_length"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_bit_string_get_length/"
description: "ASN1_BIT_STRING_set1, ASN1_BIT_STRING_set_bit, ASN1_BIT_STRING_get_bit, ASN1_BIT_STRING_check, ASN1_BIT_STRING_name_print, ASN1_BIT_STRING_num_asc, ASN1_BIT_STRING_set_asc, ASN1_BIT_STRING_get_length – ASN1_BIT_STRING accessors"
---

<p>ASN1_BIT_STRING_set1, ASN1_BIT_STRING_set_bit, ASN1_BIT_STRING_get_bit, ASN1_BIT_STRING_check, ASN1_BIT_STRING_name_print, ASN1_BIT_STRING_num_asc, ASN1_BIT_STRING_set_asc, ASN1_BIT_STRING_get_length – ASN1_BIT_STRING accessors</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;openssl/asn1.h&gt;
  typedef struct BIT_STRING_BITNAME_st {
      int bitnum;
      const char *lname;
      const char *sname;
  } BIT_STRING_BITNAME;
  int ASN1_BIT_STRING_set_bit(ASN1_BIT_STRING *a, int n, int value);
  int ASN1_BIT_STRING_get_bit(const ASN1_BIT_STRING *a, int n);
  int ASN1_BIT_STRING_check(const ASN1_BIT_STRING *a,
    const unsigned char *flags, int flags_len);
  int ASN1_BIT_STRING_name_print(BIO *out, ASN1_BIT_STRING *bs,
    BIT_STRING_BITNAME *tbl, int indent);
  int ASN1_BIT_STRING_num_asc(const char *name, BIT_STRING_BITNAME *tbl);
  int ASN1_BIT_STRING_set_asc(ASN1_BIT_STRING *bs, const char *name,
    int value, BIT_STRING_BITNAME *tbl);
  int ASN1_BIT_STRING_get_length(const ASN1_BIT_STRING *bitstr,
    size_t *length, int *unused_bits);
  int ASN1_BIT_STRING_set1(ASN1_BIT_STRING *bitstr, const uint8_t *data,
    size_t length, int unused_bits);</code></pre><h2>DESCRIPTION</h2>
<p>The ASN.1 BIT STRING type holds a bit string of arbitrary bit length. In the distinguished encoding rules DER, its bits are encoded in groups of eight, leaving between zero and seven bits of the last octet unused. If there are unused bits, they must all be set to zero.</p>
<p><b>ASN1_BIT_STRING_set_bit()</b> sets the <i>n</i>th bit (counted from 0 as the least significant bit) of a bit string <i>a</i> to <i>value</i> which is interpreted as a boolean.</p>
<p><b>ASN1_BIT_STRING_get_bit()</b> returns the bit value of the <i>n</i>th bit in the bit string <i>a</i>.</p>
<p><b>ASN1_BIT_STRING_check()</b> checks if the <i>a</i> bit string contains only bits specified by the <i>flags</i> vector. <i>flags_len</i> is the length of <i>flags</i> in bytes.</p>
<p><b>ASN1_BIT_STRING_name_print()</b> prints the corresponding bit name specified in <i>tbl</i> to <i>out</i> based on the bit string <i>bs</i>. <i>indent</i> might be specified for a number of spaces to indent the line.</p>
<p><b>ASN1_BIT_STRING_num_asc()</b> searches for the provided <i>name</i> in <i>lname</i> and <i>sname</i> fields of <i>tbl</i>'s elements and returns the corresponding <i>bitnum</i> field value in case there is a match found.</p>
<p><b>ASN1_BIT_STRING_set_asc()</b> sets the corresponding bit to <i>name</i> in <i>bs</i> based on the conversion table <i>tbl</i>.</p>
<p><b>ASN1_BIT_STRING_get_length()</b> returns the number of octets in <i>bitstr</i> containing bit values in <i>length</i> and the number of unused bits in the last octet in <i>unused_bits</i>. The value returned in <i>unused_bits</i> is guaranteed to be between 0 and 7, inclusive.</p>
<p><b>ASN1_BIT_STRING_set1()</b> sets the type of <i>bitstr</i> to <i>V_ASN1_BIT_STRING</i> and its octets to the bits in the byte string <i>data</i> of length <i>length</i> octets, making sure that the last <i>unused_bits</i> bits in the last byte are zero.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_BIT_STRING_set_bit()</b> returns 1 on success or 0 on incorrect input values.</p>
<p><b>ASN1_BIT_STRING_get_bit()</b> returns the value of the requested bit or 0 when data not available for the requested arguments.</p>
<p><b>ASN1_BIT_STRING_check()</b> returns 0 if there is at least one bit set in <i>a</i> which is not specified in <i>flags</i>, 1 otherwise.</p>
<p><b>ASN1_BIT_STRING_name_print()</b> returns 1 on success, or 0 when the print functions fail.</p>
<p><b>ASN1_BIT_STRING_num_asc()</b> returns the bit number of the requested <i>name</i> or -1 when the name was not found.</p>
<p><b>ASN1_BIT_STRING_set_asc()</b> returns 1 on success or 0 on failure.</p>
<p><b>ASN1_BIT_STRING_get_length()</b> returns 1 on success or 0 if the encoding of <i>bitstr</i> is internally inconsistent, or if one of <i>bitstr</i>, <i>length</i>, or <i>unused_bits</i> is NULL.</p>
<p><b>ASN1_BIT_STRING_set1()</b> returns 1 on success or 0 if memory allocation fails or if <i>bitstr</i> is NULL , <i>length</i> is too large, <i>length</i>is zero and <i>unused_bits</i> is nonzero, <i>unused_bits</i> is less than 0 or greater than 7, or any unused bit in the last octet of <i>data</i> is nonzero.</p> <h2>HISTORY</h2>
<p>Functions <b>ASN1_BIT_STRING_get_length()</b> and <b>ASN1_BIT_STRING_set1()</b> were added in OpenSSL version 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
