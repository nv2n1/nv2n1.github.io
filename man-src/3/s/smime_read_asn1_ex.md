---
title: "SMIME_read_ASN1_ex(3)"
name: "smime_read_asn1_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime_read_asn1_ex/"
description: "SMIME_read_ASN1_ex, SMIME_read_ASN1 – parse S/MIME message"
---

<p>SMIME_read_ASN1_ex, SMIME_read_ASN1 – parse S/MIME message</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/asn1.h&gt;
 ASN1_VALUE *SMIME_read_ASN1_ex(BIO *in, int flags, BIO **bcont,
                                const ASN1_ITEM *it, ASN1_VALUE **x,
                                OSSL_LIB_CTX *libctx, const char *propq);
 ASN1_VALUE *SMIME_read_ASN1(BIO *in, BIO **bcont, const ASN1_ITEM *it);</code></pre><h2>DESCRIPTION</h2>
<p><b>SMIME_read_ASN1_ex()</b> parses a message in S/MIME format.</p>
<p><i>in</i> is a BIO to read the message from. If the <i>flags</i> argument contains <b>CMS_BINARY</b> then the input is assumed to be in binary format and is not translated to canonical form. If in addition <b>SMIME_ASCIICRLF</b> is set then the binary input is assumed to be followed by <b>CR</b> and <b>LF</b> characters, else only by an <b>LF</b> character. <i>x</i> can be used to optionally supply a previously created <i>it</i> ASN1_VALUE object (such as CMS_ContentInfo or PKCS7), it can be set to NULL. Valid values that can be used by ASN.1 structure <i>it</i> are ASN1_ITEM_rptr(PKCS7) or ASN1_ITEM_rptr(CMS_ContentInfo). Any algorithm fetches that occur during the operation will use the <b>OSSL_LIB_CTX</b> supplied in the <i>libctx</i> parameter, and use the property query string <i>propq</i> See &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further details about algorithm fetching.</p>
<p>If cleartext signing is used then the content is saved in a memory bio which is written to <i>*bcont</i>, otherwise <i>*bcont</i> is set to NULL.</p>
<p>The parsed ASN1_VALUE structure is returned or NULL if an error occurred.</p>
<p><b>SMIME_read_ASN1()</b> is similar to <b>SMIME_read_ASN1_ex()</b> but sets the value of <i>x</i> to NULL and the value of <i>flags</i> to 0.</p> <h2>NOTES</h2>
<p>The higher level functions <b>SMIME_read_CMS_ex</b>(3) and <b>SMIME_read_PKCS7_ex</b>(3) should be used instead of <b>SMIME_read_ASN1_ex()</b>.</p>
<p>To support future functionality if <i>bcont</i> is not NULL <i>*bcont</i> should be initialized to NULL.</p> <h2>BUGS</h2>
<p>The MIME parser used by <b>SMIME_read_ASN1_ex()</b> is somewhat primitive. While it will handle most S/MIME messages more complex compound formats may not work.</p>
<p>The use of a memory BIO to hold the signed content limits the size of message which can be processed due to memory restraints: a streaming single pass option should be available.</p> <h2>RETURN VALUES</h2>
<p><b>SMIME_read_ASN1_ex()</b> and <b>SMIME_read_ASN1()</b> return a valid <b>ASN1_VALUE</b> structure or <b>NULL</b> if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>SMIME_read_CMS_ex</b>(3), <b>SMIME_read_PKCS7_ex</b>(3), <b>SMIME_write_ASN1</b>(3), <b>SMIME_write_ASN1_ex</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>SMIME_read_ASN1_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
