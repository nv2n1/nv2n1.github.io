---
title: "i2d_re_X509_CRL_tbs(3)"
name: "i2d_re_x509_crl_tbs"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i2d_re_x509_crl_tbs/"
description: "d2i_X509_AUX, i2d_X509_AUX, i2d_re_X509_tbs, i2d_re_X509_CRL_tbs, i2d_re_X509_REQ_tbs – X509 encode and decode functions"
---

<p>d2i_X509_AUX, i2d_X509_AUX, i2d_re_X509_tbs, i2d_re_X509_CRL_tbs, i2d_re_X509_REQ_tbs – X509 encode and decode functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 X509 *d2i_X509_AUX(X509 **px, const unsigned char **in, long len);
 int i2d_X509_AUX(const X509 *x, unsigned char **out);
 int i2d_re_X509_tbs(X509 *x, unsigned char **out);
 int i2d_re_X509_CRL_tbs(X509_CRL *crl, unsigned char **pp);
 int i2d_re_X509_REQ_tbs(X509_REQ *req, unsigned char **pp);</code></pre><h2>DESCRIPTION</h2>
<p>The X509 encode and decode routines encode and parse an <b>X509</b> structure, which represents an X509 certificate.</p>
<p><b>d2i_X509_AUX()</b> is similar to <b>d2i_X509</b>(3) but the input is expected to consist of an X509 certificate followed by auxiliary trust information. This is used by the PEM routines to read &quot;TRUSTED CERTIFICATE&quot; objects. This function should not be called on untrusted input.</p>
<p><b>i2d_X509_AUX()</b> is similar to <b>i2d_X509</b>(3), but the encoded output contains both the certificate and any auxiliary trust information. This is used by the PEM routines to write &quot;TRUSTED CERTIFICATE&quot; objects. Note that this is a non-standard OpenSSL-specific data format.</p>
<p><b>i2d_re_X509_tbs()</b> is similar to <b>i2d_X509</b>(3) except it encodes only the TBSCertificate portion of the certificate. <b>i2d_re_X509_CRL_tbs()</b> and <b>i2d_re_X509_REQ_tbs()</b> are analogous for CRL and certificate request, respectively. The &quot;re&quot; in <b>i2d_re_X509_tbs</b> stands for &quot;re-encode&quot;, and ensures that a fresh encoding is generated in case the object has been modified after creation (see the BUGS section).</p>
<p>The encoding of the TBSCertificate portion of a certificate is cached in the <b>X509</b> structure internally to improve encoding performance and to ensure certificate signatures are verified correctly in some certificates with broken (non-DER) encodings.</p>
<p>If, after modification, the <b>X509</b> object is re-signed with <b>X509_sign()</b>, the encoding is automatically renewed. Otherwise, the encoding of the TBSCertificate portion of the <b>X509</b> can be manually renewed by calling <b>i2d_re_X509_tbs()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>d2i_X509_AUX()</b> returns a valid <b>X509</b> structure or NULL if an error occurred.</p>
<p><b>i2d_X509_AUX()</b> returns the length of encoded data or -1 on error.</p>
<p><b>i2d_re_X509_tbs()</b>, <b>i2d_re_X509_CRL_tbs()</b> and <b>i2d_re_X509_REQ_tbs()</b> return the length of encoded data or &lt;=0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3) <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
