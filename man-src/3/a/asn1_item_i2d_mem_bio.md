---
title: "ASN1_item_i2d_mem_bio(3)"
name: "asn1_item_i2d_mem_bio"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_item_i2d_mem_bio/"
description: "ASN1_item_d2i_ex, ASN1_item_d2i, ASN1_item_d2i_bio_ex, ASN1_item_d2i_bio, ASN1_item_d2i_fp_ex, ASN1_item_d2i_fp, ASN1_item_i2d_mem_bio, ASN1_item_pack, ASN1_item_unpack_ex, ASN1_item_unpack – decode and encode DER-encoded ASN.1 structures"
---

<p>ASN1_item_d2i_ex, ASN1_item_d2i, ASN1_item_d2i_bio_ex, ASN1_item_d2i_bio, ASN1_item_d2i_fp_ex, ASN1_item_d2i_fp, ASN1_item_i2d_mem_bio, ASN1_item_pack, ASN1_item_unpack_ex, ASN1_item_unpack – decode and encode DER-encoded ASN.1 structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_VALUE *ASN1_item_d2i_ex(ASN1_VALUE **pval, const unsigned char **in,
                              long len, const ASN1_ITEM *it,
                              OSSL_LIB_CTX *libctx, const char *propq);
 ASN1_VALUE *ASN1_item_d2i(ASN1_VALUE **pval, const unsigned char **in,
                           long len, const ASN1_ITEM *it);
 void *ASN1_item_d2i_bio_ex(const ASN1_ITEM *it, BIO *in, void *x,
                            OSSL_LIB_CTX *libctx, const char *propq);
 void *ASN1_item_d2i_bio(const ASN1_ITEM *it, BIO *in, void *x);
 void *ASN1_item_d2i_fp_ex(const ASN1_ITEM *it, FILE *in, void *x,
                           OSSL_LIB_CTX *libctx, const char *propq);
 void *ASN1_item_d2i_fp(const ASN1_ITEM *it, FILE *in, void *x);
 BIO *ASN1_item_i2d_mem_bio(const ASN1_ITEM *it, const ASN1_VALUE *val);
 ASN1_STRING *ASN1_item_pack(void *obj, const ASN1_ITEM *it, ASN1_STRING **oct);
 void *ASN1_item_unpack(const ASN1_STRING *oct, const ASN1_ITEM *it);
 void *ASN1_item_unpack_ex(const ASN1_STRING *oct, const ASN1_ITEM *it,
                          OSSL_LIB_CTX *libctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>ASN1_item_d2i_ex()</b> decodes the contents of the data stored in <i>*in</i> of length <i>len</i> which must be a DER-encoded ASN.1 structure, using the ASN.1 template <i>it</i>. It places the result in <i>*pval</i> unless <i>pval</i> is NULL. If <i>*pval</i> is non-NULL on entry then the <b>ASN1_VALUE</b> present there will be reused. Otherwise a new <b>ASN1_VALUE</b> will be allocated. If any algorithm fetches are required during the process then they will use the <b>OSSL_LIB_CTX</b>provided in the <i>libctx</i> parameter and the property query string in <i>propq</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for more information about algorithm fetching. On exit <i>*in</i> will be updated to point to the next byte in the buffer after the decoded structure.</p>
<p><b>ASN1_item_d2i()</b> is the same as <b>ASN1_item_d2i_ex()</b> except that the default OSSL_LIB_CTX is used (i.e. NULL) and with a NULL property query string.</p>
<p><b>ASN1_item_d2i_bio_ex()</b> decodes the contents of its input BIO <i>in</i>, which must be a DER-encoded ASN.1 structure, using the ASN.1 template <i>it</i> and places the result in <i>*pval</i> unless <i>pval</i> is NULL. If <i>in</i> is NULL it returns NULL, else a pointer to the parsed structure. If any algorithm fetches are required during the process then they will use the <b>OSSL_LIB_CTX</b> provided in the <i>libctx</i> parameter and the property query string in <i>propq</i>. See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for more information about algorithm fetching.</p>
<p>When reading from <i>in</i>, decoding consumes one complete DER-encoded structure and leaves any following bytes in the BIO, so concatenated structures can be read with successive calls. Reaching the end of the input cleanly, at a structure boundary, is not treated as an error: the function returns NULL without adding to the error queue. If the end of the input is reached in the middle of a structure, or an indefinite-length value is missing its end-of-contents octets (that is, the input is truncated), an error is queued with reason code <b>ASN1_R_NOT_ENOUGH_DATA</b>. The same applies to <b>ASN1_item_d2i_fp_ex()</b>.</p>
<p><b>ASN1_item_d2i_bio()</b> is the same as <b>ASN1_item_d2i_bio_ex()</b> except that the default <b>OSSL_LIB_CTX</b> is used (i.e. NULL) and with a NULL property query string.</p>
<p><b>ASN1_item_d2i_fp_ex()</b> is the same as <b>ASN1_item_d2i_bio_ex()</b> except that a FILE pointer is provided instead of a BIO.</p>
<p><b>ASN1_item_d2i_fp()</b> is the same as <b>ASN1_item_d2i_fp_ex()</b> except that the default <b>OSSL_LIB_CTX</b> is used (i.e. NULL) and with a NULL property query string.</p>
<p><b>ASN1_item_i2d_mem_bio()</b> encodes the given ASN.1 value <i>val</i> using the ASN.1 template <i>it</i> and returns the result in a memory BIO.</p>
<p><b>ASN1_item_pack()</b> encodes the given ASN.1 value in <i>obj</i> using the ASN.1 template <i>it</i> and returns an <b>ASN1_STRING</b> object. If the passed in <i>*oct</i> is not NULL then this is used to store the returned result, otherwise a new <b>ASN1_STRING</b> object is created. If <i>oct</i> is not NULL and <i>*oct</i> is NULL then the returned return is also set into <i>*oct</i>. If there is an error the optional passed in <b>ASN1_STRING</b> will not be freed, but the previous value may be cleared when ASN1_STRING_set0(*oct, NULL, 0) is called internally.</p>
<p><b>ASN1_item_unpack()</b> uses <b>ASN1_item_d2i()</b> to decode the DER-encoded <b>ASN1_STRING</b> <i>oct</i> using the ASN.1 template <i>it</i>.</p>
<p><b>ASN1_item_unpack_ex()</b> is similar to <b>ASN1_item_unpack()</b>, but uses <b>ASN1_item_d2i_ex()</b> so that the <i>libctx</i> and <i>propq</i> can be used when doing algorithm fetching.</p> <h2>RETURN VALUES</h2>
<p><b>ASN1_item_d2i_bio()</b>, <b>ASN1_item_unpack_ex()</b> and <b>ASN1_item_unpack()</b> return a pointer to an <b>ASN1_VALUE</b> or NULL on error.</p>
<p>The <b>ASN1_item_d2i_bio()</b> and <b>ASN1_item_d2i_fp()</b> functions, including their <b>_ex</b> variants, also return NULL at a clean end of input. In that case the error queue is left unchanged, so a caller reading concatenated structures in a loop can distinguish a clean end of input from a decoding error by inspecting the error queue, for example with <b>ERR_peek_error</b>(3).</p>
<p><b>ASN1_item_i2d_mem_bio()</b> returns a pointer to a memory BIO or NULL on error.</p>
<p><b>ASN1_item_pack()</b> returns a pointer to an <b>ASN1_STRING</b> or NULL on error.</p> <h2>HISTORY</h2>
<p>The functions <b>ASN1_item_d2i_ex()</b>, <b>ASN1_item_d2i_bio_ex()</b>, <b>ASN1_item_d2i_fp_ex()</b> and <b>ASN1_item_i2d_mem_bio()</b> were added in OpenSSL 3.0.</p>
<p>The function <b>ASN1_item_unpack_ex()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
