---
title: "PEM_bytes_read_bio_secmem(3)"
name: "pem_bytes_read_bio_secmem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pem_bytes_read_bio_secmem/"
description: "PEM_bytes_read_bio, PEM_bytes_read_bio_secmem – read a PEM-encoded data structure from a BIO"
---

<p>PEM_bytes_read_bio, PEM_bytes_read_bio_secmem – read a PEM-encoded data structure from a BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pem.h&gt;
 int PEM_bytes_read_bio(unsigned char **pdata, long *plen, char **pnm,
                        const char *name, BIO *bp, pem_password_cb *cb,
                        void *u);
 int PEM_bytes_read_bio_secmem(unsigned char **pdata, long *plen, char **pnm,
                               const char *name, BIO *bp, pem_password_cb *cb,
                               void *u);</code></pre><h2>DESCRIPTION</h2>
<p><b>PEM_bytes_read_bio()</b> reads PEM-formatted (IETF RFC 1421 and IETF RFC 7468) data from the BIO <i>bp</i> for the data type given in <i>name</i> (RSA PRIVATE KEY, CERTIFICATE, etc.). If multiple PEM-encoded data structures are present in the same stream, <b>PEM_bytes_read_bio()</b> will skip non-matching data types and continue reading. Non-PEM data present in the stream may cause an error.</p>
<p>The PEM header may indicate that the following data is encrypted; if so, the data will be decrypted, waiting on user input to supply a passphrase if needed. The password callback <i>cb</i> and rock <i>u</i> are used to obtain the decryption passphrase, if applicable.</p>
<p>Some data types have compatibility aliases, such as a file containing X509 CERTIFICATE matching a request for the deprecated type CERTIFICATE. The actual type indicated by the file is returned in <i>*pnm</i> if <i>pnm</i> is non-NULL. The caller must free the storage pointed to by <i>*pnm</i>.</p>
<p>The returned data is the DER-encoded form of the requested type, in <i>*pdata</i> with length <i>*plen</i>. The caller must free the storage pointed to by <i>*pdata</i>.</p>
<p><b>PEM_bytes_read_bio_secmem()</b> is similar to <b>PEM_bytes_read_bio()</b>, but uses memory from the secure heap for its temporary buffers and the storage returned in <i>*pdata</i> and <i>*pnm</i>. Accordingly, the caller must use <b>OPENSSL_secure_free()</b> to free that storage.</p> <h2>NOTES</h2>
<p><b>PEM_bytes_read_bio_secmem()</b> only enforces that the secure heap is used for storage allocated within the PEM processing stack. The BIO stack from which input is read may also use temporary buffers, which are not necessarily allocated from the secure heap. In cases where it is desirable to ensure that the contents of the PEM file only appears in memory from the secure heap, care is needed in generating the BIO passed as <i>bp</i>. In particular, the use of <b>BIO_s_file()</b> indicates the use of the operating system stdio functionality, which includes buffering as a feature; <b>BIO_s_fd()</b> is likely to be more appropriate in such cases.</p>
<p>These functions make no assumption regarding the pass phrase received from the password callback. It will simply be treated as a byte sequence.</p> <h2>RETURN VALUES</h2>
<p><b>PEM_bytes_read_bio()</b> and <b>PEM_bytes_read_bio_secmem()</b> return 1 for success or 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>PEM_read_bio_ex</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p><b>PEM_bytes_read_bio_secmem()</b> was introduced in OpenSSL 1.1.1</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
