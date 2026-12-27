---
title: "PKCS7_decrypt(3)"
name: "pkcs7_decrypt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs7_decrypt/"
description: "PKCS7_decrypt – decrypt content from a PKCS#7 envelopedData structure"
---

<p>PKCS7_decrypt – decrypt content from a PKCS#7 envelopedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 int PKCS7_decrypt(PKCS7 *p7, EVP_PKEY *pkey, X509 *cert, BIO *data, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS7_decrypt()</b> extracts and decrypts the content from a PKCS#7 envelopedData structure. <b>pkey</b> is the private key of the recipient, <b>cert</b> is the recipients certificate, <b>data</b> is a BIO to write the content to and <b>flags</b> is an optional set of flags.</p> <h2>NOTES</h2>
<p>Although the recipients certificate is not needed to decrypt the data it is needed to locate the appropriate (of possible several) recipients in the PKCS#7 structure.</p>
<p>When RSA PKCS#1 v1.5 Key Transport is in use, the invoked <b>EVP_PKEY_decrypt()</b> will use implicit rejection mechanism. It always returns the result of RSA decryption of the symmetric key to avoid Marvin attack. This result is deterministic and can happen to match the symmetric cipher used for the content encryption. In case when the certificate is not provided, the last RecipientInfo producing the key looking valid will be used. It may cause getting garbage content on decryption.</p>
<p>The following flags can be passed in the <b>flags</b> parameter.</p>
<p>If the <b>PKCS7_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are deleted from the content. If the content is not of type <b>text/plain</b> then an error is returned.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS7_decrypt()</b> returns either 1 for success or 0 for failure. The error can be obtained from <b>ERR_get_error</b>(3)</p> <h2>BUGS</h2>
<p><b>PKCS7_decrypt()</b> must be passed the correct recipient key and certificate. It would be better if it could look up the correct key and certificate from a database.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>PKCS7_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
