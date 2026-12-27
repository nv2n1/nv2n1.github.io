---
title: "ASN1_ENUMERATED_get_int64(3)"
name: "asn1_enumerated_get_int64"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_enumerated_get_int64/"
description: "ASN1_INTEGER_get_uint64, ASN1_INTEGER_set_uint64, ASN1_INTEGER_get_int64, ASN1_INTEGER_get, ASN1_INTEGER_set_int64, ASN1_INTEGER_set, BN_to_ASN1_INTEGER, ASN1_INTEGER_to_BN, ASN1_ENUMERATED_get_int64, ASN1_ENUMERATED_get, ASN1_ENUMERATED_set_int64, ASN1_ENUMERATED_set, BN_to_ASN1_ENUMERATED, ASN1_ENUMERATED_to_BN – ASN.1 INTEGER and ENUMERATED utilities"
---

<p>ASN1_INTEGER_get_uint64, ASN1_INTEGER_set_uint64, ASN1_INTEGER_get_int64, ASN1_INTEGER_get, ASN1_INTEGER_set_int64, ASN1_INTEGER_set, BN_to_ASN1_INTEGER, ASN1_INTEGER_to_BN, ASN1_ENUMERATED_get_int64, ASN1_ENUMERATED_get, ASN1_ENUMERATED_set_int64, ASN1_ENUMERATED_set, BN_to_ASN1_ENUMERATED, ASN1_ENUMERATED_to_BN - ASN.1 INTEGER and ENUMERATED utilities</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 int ASN1_INTEGER_get_int64(int64_t *pr, const ASN1_INTEGER *a);
 long ASN1_INTEGER_get(const ASN1_INTEGER *a);
 int ASN1_INTEGER_set_int64(ASN1_INTEGER *a, int64_t r);
 int ASN1_INTEGER_set(ASN1_INTEGER *a, long v);
 int ASN1_INTEGER_get_uint64(uint64_t *pr, const ASN1_INTEGER *a);
 int ASN1_INTEGER_set_uint64(ASN1_INTEGER *a, uint64_t r);
 ASN1_INTEGER *BN_to_ASN1_INTEGER(const BIGNUM *bn, ASN1_INTEGER *ai);
 BIGNUM *ASN1_INTEGER_to_BN(const ASN1_INTEGER *ai, BIGNUM *bn);
 int ASN1_ENUMERATED_get_int64(int64_t *pr, const ASN1_ENUMERATED *a);
 long ASN1_ENUMERATED_get(const ASN1_ENUMERATED *a);
 int ASN1_ENUMERATED_set_int64(ASN1_ENUMERATED *a, int64_t r);
 int ASN1_ENUMERATED_set(ASN1_ENUMERATED *a, long v);
 ASN1_ENUMERATED *BN_to_ASN1_ENUMERATED(const BIGNUM *bn, ASN1_ENUMERATED *ai);
 BIGNUM *ASN1_ENUMERATED_to_BN(const ASN1_ENUMERATED *ai, BIGNUM *bn);</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert to and from <b>ASN1_INTEGER</b> and <b>ASN1_ENUMERATED</b> structures.</p>
<p><b>ASN1_INTEGER_get_int64()</b> converts an <b>ASN1_INTEGER</b> into an <b>int64_t</b> type If successful it returns 1 and sets <i>*pr</i> to the value of <i>a</i>. If it fails (due to invalid type or the value being too big to fit into an <b>int64_t</b> type) it returns 0.</p>
<p><b>ASN1_INTEGER_get_uint64()</b> is similar to <b>ASN1_INTEGER_get_int64_t()</b> except it converts to a <b>uint64_t</b> type and an error is returned if the passed integer is negative.</p>
<p><b>ASN1_INTEGER_get()</b> also returns the value of <i>a</i> but it returns 0 if <i>a</i> is NULL and -1 on error (which is ambiguous because -1 is a legitimate value for an <b>ASN1_INTEGER</b>). New applications should use <b>ASN1_INTEGER_get_int64()</b> instead.</p>
<p><b>ASN1_INTEGER_set_int64()</b> sets the value of <b>ASN1_INTEGER</b> <i>a</i> to the <b>int64_t</b> value <i>r</i>.</p>
<p><b>ASN1_INTEGER_set_uint64()</b> sets the value of <b>ASN1_INTEGER</b> <i>a</i> to the <b>uint64_t</b> value <i>r</i>.</p>
<p><b>ASN1_INTEGER_set()</b> sets the value of <b>ASN1_INTEGER</b> <i>a</i> to the <i>long</i> value <i>v</i>.</p>
<p><b>BN_to_ASN1_INTEGER()</b> converts <b>BIGNUM</b> <i>bn</i> to an <b>ASN1_INTEGER</b>. If <i>ai</i> is NULL a new <b>ASN1_INTEGER</b> structure is returned. If <i>ai</i> is not NULL then the existing structure will be used instead.</p>
<p><b>ASN1_INTEGER_to_BN()</b> converts ASN1_INTEGER <i>ai</i> into a <b>BIGNUM</b>. If <i>bn</i> is NULL a new <b>BIGNUM</b> structure is returned. If <i>bn</i> is not NULL then the existing structure will be used instead.</p>
<p><b>ASN1_ENUMERATED_get_int64()</b>, <b>ASN1_ENUMERATED_set_int64()</b>, <b>ASN1_ENUMERATED_set()</b>, <b>BN_to_ASN1_ENUMERATED()</b> and <b>ASN1_ENUMERATED_to_BN()</b> behave in an identical way to their ASN1_INTEGER counterparts except they operate on an <b>ASN1_ENUMERATED</b> value.</p>
<p><b>ASN1_ENUMERATED_get()</b> returns the value of <i>a</i> in a similar way to <b>ASN1_INTEGER_get()</b> but it returns <b>0xffffffffL</b> if the value of <i>a</i> will not fit in a long type. New applications should use <b>ASN1_ENUMERATED_get_int64()</b> instead.</p> <h2>NOTES</h2>
<p>In general an <b>ASN1_INTEGER</b> or <b>ASN1_ENUMERATED</b> type can contain an integer of almost arbitrary size and so cannot always be represented by a C <b>int64_t</b> type. However, in many cases (for example version numbers) they represent small integers which can be more easily manipulated if converted to an appropriate C integer type.</p> <h2>BUGS</h2>
<p>The ambiguous return values of <b>ASN1_INTEGER_get()</b> and <b>ASN1_ENUMERATED_get()</b> mean these functions should be avoided if possible. They are retained for compatibility. Normally the ambiguous return values are not legitimate values for the fields they represent.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_INTEGER_set_int64()</b>, <b>ASN1_INTEGER_set()</b>, <b>ASN1_ENUMERATED_set_int64()</b> and <b>ASN1_ENUMERATED_set()</b> return 1 for success and 0 for failure. They will only fail if a memory allocation error occurs.</p>
<p><b>ASN1_INTEGER_get_int64()</b> and <b>ASN1_ENUMERATED_get_int64()</b> return 1 for success and 0 for failure. They will fail if the passed type is incorrect (this will only happen if there is a programming error) or if the value exceeds the range of an <b>int64_t</b> type.</p>
<p><b>BN_to_ASN1_INTEGER()</b> and <b>BN_to_ASN1_ENUMERATED()</b> return an <b>ASN1_INTEGER</b> or <b>ASN1_ENUMERATED</b> structure respectively or NULL if an error occurs. They will only fail due to a memory allocation error.</p>
<p><b>ASN1_INTEGER_to_BN()</b> and <b>ASN1_ENUMERATED_to_BN()</b> return a <b>BIGNUM</b> structure or NULL if an error occurs. They can fail if the passed type is incorrect (due to programming error) or due to a memory allocation failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>HISTORY</h2>
<p><b>ASN1_INTEGER_set_int64()</b>, <b>ASN1_INTEGER_get_int64()</b>, <b>ASN1_ENUMERATED_set_int64()</b> and <b>ASN1_ENUMERATED_get_int64()</b> were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
