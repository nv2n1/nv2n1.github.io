---
title: "PKCS7_encrypt_ex(3)"
name: "pkcs7_encrypt_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs7_encrypt_ex/"
description: "PKCS7_encrypt_ex, PKCS7_encrypt – create a PKCS#7 envelopedData structure"
---

<p>PKCS7_encrypt_ex, PKCS7_encrypt – create a PKCS#7 envelopedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs7.h&gt;
 PKCS7 *PKCS7_encrypt_ex(const STACK_OF(X509) *certs, BIO *in,
                         const EVP_CIPHER *cipher, int flags,
                         OSSL_LIB_CTX *libctx, const char *propq);
 PKCS7 *PKCS7_encrypt(const STACK_OF(X509) *certs, BIO *in,
                      const EVP_CIPHER *cipher, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS7_encrypt_ex()</b> creates and returns a PKCS#7 envelopedData structure. <i>certs</i> is a list of recipient certificates. <i>in</i> is the content to be encrypted. <i>cipher</i> is the symmetric cipher to use. <i>flags</i> is an optional set of flags. The library context <i>libctx</i> and the property query <i>propq</i> are used when retrieving algorithms from providers.</p>
<p>Only RSA keys are supported in PKCS#7 and envelopedData so the recipient certificates supplied to this function must all contain RSA public keys, though they do not have to be signed using the RSA algorithm.</p>
<p><b>EVP_des_ede3_cbc()</b> (triple DES) is the algorithm of choice for S/MIME use because most clients will support it.</p>
<p>Some old &quot;export grade&quot; clients may only support weak encryption using 40 or 64 bit RC2. These can be used by passing <b>EVP_rc2_40_cbc()</b> and <b>EVP_rc2_64_cbc()</b> respectively.</p>
<p>The algorithm passed in the <b>cipher</b> parameter must support ASN1 encoding of its parameters.</p>
<p>Many browsers implement a &quot;sign and encrypt&quot; option which is simply an S/MIME envelopedData containing an S/MIME signed message. This can be readily produced by storing the S/MIME signed message in a memory BIO and passing it to <b>PKCS7_encrypt()</b>.</p>
<p>The following flags can be passed in the <b>flags</b> parameter.</p>
<p>If the <b>PKCS7_TEXT</b> flag is set MIME headers for type <b>text/plain</b> are prepended to the data.</p>
<p>Normally the supplied content is translated into MIME canonical format (as required by the S/MIME specifications) if <b>PKCS7_BINARY</b> is set no translation occurs. This option should be used if the supplied data is in binary format otherwise the translation will corrupt it. If <b>PKCS7_BINARY</b> is set then <b>PKCS7_TEXT</b> is ignored.</p>
<p>If the <b>PKCS7_STREAM</b> flag is set a partial <b>PKCS7</b> structure is output suitable for streaming I/O: no data is read from the BIO <b>in</b>.</p>
<p>If the flag <b>PKCS7_STREAM</b> is set the returned <b>PKCS7</b> structure is <b>not</b> complete and outputting its contents via a function that does not properly finalize the <b>PKCS7</b> structure will give unpredictable results.</p>
<p>Several functions including <b>SMIME_write_PKCS7()</b>, <b>i2d_PKCS7_bio_stream()</b>, <b>PEM_write_bio_PKCS7_stream()</b> finalize the structure. Alternatively finalization can be performed by obtaining the streaming ASN1 <b>BIO</b> directly using <b>BIO_new_PKCS7()</b>.</p>
<p><b>PKCS7_encrypt()</b> is similar to <b>PKCS7_encrypt_ex()</b> but uses default values of NULL for the library context <i>libctx</i> and the property query <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS7_encrypt_ex()</b> and <b>PKCS7_encrypt()</b> return either a PKCS7 structure or NULL if an error occurred. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>PKCS7_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p>The function <b>PKCS7_encrypt_ex()</b> was added in OpenSSL 3.0.</p>
<p>The <b>PKCS7_STREAM</b> flag was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
