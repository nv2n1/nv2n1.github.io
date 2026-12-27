---
title: "SMIME_write_ASN1_ex(3)"
name: "smime_write_asn1_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime_write_asn1_ex/"
description: "SMIME_write_ASN1_ex, SMIME_write_ASN1 – convert structure to S/MIME format"
---

<p>SMIME_write_ASN1_ex, SMIME_write_ASN1 – convert structure to S/MIME format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 int SMIME_write_ASN1_ex(BIO *out, ASN1_VALUE *val, BIO *data, int flags,
                         int ctype_nid, int econt_nid,
                         STACK_OF(X509_ALGOR) *mdalgs, const ASN1_ITEM *it,
                         OSSL_LIB_CTX *libctx, const char *propq);
 int SMIME_write_ASN1(BIO *out,
     ASN1_VALUE *val, BIO *data, int flags, int ctype_nid, int econt_nid,
     STACK_OF(X509_ALGOR) *mdalgs, const ASN1_ITEM *it);</code></pre><h2>DESCRIPTION</h2>
<p><b>SMIME_write_ASN1_ex()</b> adds the appropriate MIME headers to an object structure to produce an S/MIME message.</p>
<p><i>out</i> is the BIO to write the data to. <i>value</i> is the appropriate ASN1_VALUE structure (either CMS_ContentInfo or PKCS7). If streaming is enabled then the content must be supplied via <i>data</i>. <i>flags</i> is an optional set of flags. <i>ctype_nid</i> is the NID of the content type, <i>econt_nid</i> is the NID of the embedded content type and <i>mdalgs</i> is a list of signed data digestAlgorithms. Valid values that can be used by the ASN.1 structure <i>it</i> are ASN1_ITEM_rptr(PKCS7) or ASN1_ITEM_rptr(CMS_ContentInfo). The library context <i>libctx</i> and the property query <i>propq</i> are used when retrieving algorithms from providers.</p> <h2>NOTES</h2>
<p>The higher level functions <b>SMIME_write_CMS</b>(3) and <b>SMIME_write_PKCS7</b>(3) should be used instead of <b>SMIME_write_ASN1()</b>.</p>
<p>The following flags can be passed in the <b>flags</b> parameter.</p>
<p>If <b>CMS_DETACHED</b> is set then cleartext signing will be used, this option only makes sense for SignedData where <b>CMS_DETACHED</b> is also set when the <b>sign()</b> method is called.</p>
<p>If the <b>CMS_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are added to the content, this only makes sense if <b>CMS_DETACHED</b> is also set.</p>
<p>If the <b>CMS_STREAM</b> flag is set streaming is performed. This flag should only be set if <b>CMS_STREAM</b> was also set in the previous call to a CMS_ContentInfo or PKCS7 creation function.</p>
<p>If cleartext signing is being used and <b>CMS_STREAM</b> not set then the data must be read twice: once to compute the signature in sign method and once to output the S/MIME message.</p>
<p>If streaming is performed the content is output in BER format using indefinite length constructed encoding except in the case of signed data with detached content where the content is absent and DER format is used.</p> <h2>RETURN VALUES</h2>
<p><b>SMIME_write_ASN1_ex()</b> and <b>SMIME_write_ASN1()</b> return 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>SMIME_write_CMS</b>(3), <b>SMIME_write_PKCS7</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
