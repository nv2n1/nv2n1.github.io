---
title: "SMIME_read_PKCS7_ex(3)"
name: "smime_read_pkcs7_ex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smime_read_pkcs7_ex/"
description: "SMIME_read_PKCS7_ex, SMIME_read_PKCS7 – parse S/MIME message"
---

<p>SMIME_read_PKCS7_ex, SMIME_read_PKCS7 – parse S/MIME message</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 PKCS7 *SMIME_read_PKCS7_ex(BIO *bio, BIO **bcont, PKCS7 **p7);
 PKCS7 *SMIME_read_PKCS7(BIO *in, BIO **bcont);</code></pre><h2>DESCRIPTION</h2>
<p><b>SMIME_read_PKCS7()</b> parses a message in S/MIME format.</p>
<p><b>in</b> is a BIO to read the message from.</p>
<p>If cleartext signing is used then the content is saved in a memory bio which is written to <b>*bcont</b>, otherwise <b>*bcont</b> is set to <b>NULL</b>.</p>
<p>The parsed PKCS#7 structure is returned or <b>NULL</b> if an error occurred.</p>
<p><b>SMIME_read_PKCS7_ex()</b> is similar to <b>SMIME_read_PKCS7()</b> but can optionally supply a previously created <i>p7</i> PKCS#7 object. If <i>p7</i> is NULL then it is identical to <b>SMIME_read_PKCS7()</b>. To create a <i>p7</i> object use <b>PKCS7_new_ex</b>(3).</p> <h2>NOTES</h2>
<p>If <b>*bcont</b> is not <b>NULL</b> then the message is clear text signed. <b>*bcont</b> can then be passed to <b>PKCS7_verify()</b> with the <b>PKCS7_DETACHED</b> flag set.</p>
<p>Otherwise the type of the returned structure can be determined using <b>PKCS7_type_is_enveloped()</b>, etc.</p>
<p>To support future functionality if <b>bcont</b> is not <b>NULL</b> <b>*bcont</b> should be initialized to <b>NULL</b>. For example:</p>

<pre> BIO *cont = NULL;
 PKCS7 *p7;
 p7 = SMIME_read_PKCS7(in, &amp;cont);
</pre> <h2>BUGS</h2>
<p>The MIME parser used by <b>SMIME_read_PKCS7()</b> is somewhat primitive. While it will handle most S/MIME messages more complex compound formats may not work.</p>
<p>The parser assumes that the PKCS7 structure is always base64 encoded and will not handle the case where it is in binary format or uses quoted printable format.</p>
<p>The use of a memory BIO to hold the signed content limits the size of message which can be processed due to memory restraints: a streaming single pass option should be available.</p> <h2>RETURN VALUES</h2>
<p><b>SMIME_read_PKCS7_ex()</b> and <b>SMIME_read_PKCS7()</b> return a valid <b>PKCS7</b> structure or <b>NULL</b> if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>SMIME_read_PKCS7</b>(3), <b>PKCS7_sign</b>(3), <b>PKCS7_verify</b>(3), <b>PKCS7_encrypt</b>(3) <b>PKCS7_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>SMIME_read_PKCS7_ex()</b> was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
