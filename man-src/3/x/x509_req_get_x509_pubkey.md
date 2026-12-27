---
title: "X509_REQ_get_X509_PUBKEY(3)"
name: "x509_req_get_x509_pubkey"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_req_get_x509_pubkey/"
description: "X509_get_pubkey, X509_get0_pubkey, X509_set_pubkey, X509_get_X509_PUBKEY, X509_REQ_get_pubkey, X509_REQ_get0_pubkey, X509_REQ_set_pubkey, X509_REQ_get_X509_PUBKEY – get or set certificate or certificate request public key"
---

<p>X509_get_pubkey, X509_get0_pubkey, X509_set_pubkey, X509_get_X509_PUBKEY, X509_REQ_get_pubkey, X509_REQ_get0_pubkey, X509_REQ_set_pubkey, X509_REQ_get_X509_PUBKEY – get or set certificate or certificate request public key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 EVP_PKEY *X509_get_pubkey(const X509 *x);
 EVP_PKEY *X509_get0_pubkey(const X509 *x);
 int X509_set_pubkey(X509 *x, EVP_PKEY *pkey);
 const X509_PUBKEY *X509_get_X509_PUBKEY(const X509 *x);
 EVP_PKEY *X509_REQ_get_pubkey(X509_REQ *req);
 EVP_PKEY *X509_REQ_get0_pubkey(const X509_REQ *req);
 int X509_REQ_set_pubkey(X509_REQ *req, EVP_PKEY *pkey);
 X509_PUBKEY *X509_REQ_get_X509_PUBKEY(const X509_REQ *req);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_get_pubkey()</b> attempts to decode the public key for certificate <b>x</b>. If successful it returns the public key as an <b>EVP_PKEY</b> pointer with its reference count incremented: this means the returned key must be freed up after use. <b>X509_get0_pubkey()</b> is similar except it does <b>not</b> increment the reference count of the returned <b>EVP_PKEY</b> so it must not be freed up after use.</p>
<p><b>X509_get_X509_PUBKEY()</b> returns an internal pointer to the <b>X509_PUBKEY</b> structure which encodes the certificate of <b>x</b>. The returned value must not be freed up after use.</p>
<p><b>X509_set_pubkey()</b> attempts to set the public key for certificate <b>x</b> to <b>pkey</b>. The key <b>pkey</b> should be freed up after use.</p>
<p><b>X509_REQ_get_pubkey()</b>, <b>X509_REQ_get0_pubkey()</b>, <b>X509_REQ_set_pubkey()</b> and <b>X509_REQ_get_X509_PUBKEY()</b> are similar but operate on certificate request <b>req</b>.</p> <h2>NOTES</h2>
<p>The first time a public key is decoded the <b>EVP_PKEY</b> structure is cached in the certificate or certificate request itself. Subsequent calls return the cached structure with its reference count incremented to improve performance.</p> <h2>RETURN VALUES</h2>
<p><b>X509_get_pubkey()</b>, <b>X509_get0_pubkey()</b>, <b>X509_get_X509_PUBKEY()</b>, <b>X509_REQ_get_pubkey()</b> and <b>X509_REQ_get_X509_PUBKEY()</b> return a public key or <b>NULL</b> if no public key is present in the structure or an error occurred.</p>
<p><b>X509_set_pubkey()</b> and <b>X509_REQ_set_pubkey()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_REQ_get0_X509_PUBKEY()</b> was constified in OpenSSL 4.0.</p>
<p><b>X509_get_pubkey()</b> and <b>X509_REQ_get_pubkey()</b> are deprecated but retained for backward compatibility.</p>
<p><b>X509_get_pubkey()</b> was converted to use a const parameter in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
