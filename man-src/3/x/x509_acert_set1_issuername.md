---
title: "X509_ACERT_set1_issuerName(3)"
name: "x509_acert_set1_issuername"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_set1_issuername/"
description: "X509_NAME_hash_ex, X509_NAME_hash, X509_get_subject_name, X509_set_subject_name, X509_subject_name_hash, X509_get_issuer_name, X509_set_issuer_name, X509_issuer_name_hash, X509_REQ_get_subject_name, X509_REQ_set_subject_name, X509_ACERT_get0_issuerName, X509_ACERT_set1_issuerName, X509_CRL_get_issuer, X509_CRL_set_issuer_name – get X509_NAME hashes or get and set issuer or subject names"
---

<p>X509_NAME_hash_ex, X509_NAME_hash, X509_get_subject_name, X509_set_subject_name, X509_subject_name_hash, X509_get_issuer_name, X509_set_issuer_name, X509_issuer_name_hash, X509_REQ_get_subject_name, X509_REQ_set_subject_name, X509_ACERT_get0_issuerName, X509_ACERT_set1_issuerName, X509_CRL_get_issuer, X509_CRL_set_issuer_name - get X509_NAME hashes or get and set issuer or subject names</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 unsigned long X509_NAME_hash_ex(const X509_NAME *x, OSSL_LIB_CTX *libctx,
                                 const char *propq, int *ok);
 const X509_NAME *X509_get_subject_name(const X509 *x);
 int X509_set_subject_name(X509 *x, const X509_NAME *name);
 unsigned long X509_subject_name_hash(const X509 *x);
 const X509_NAME *X509_get_issuer_name(const X509 *x);
 int X509_set_issuer_name(X509 *x, const X509_NAME *name);
 unsigned long X509_issuer_name_hash(const X509 *x);
 const X509_NAME *X509_REQ_get_subject_name(const X509_REQ *req);
 int X509_REQ_set_subject_name(X509_REQ *req, const X509_NAME *name);
 const X509_NAME *X509_CRL_get_issuer(const X509_CRL *crl);
 int X509_CRL_set_issuer_name(X509_CRL *x, const X509_NAME *name);
 #include &lt;openssl/x509_acert.h&gt;
 X509_NAME *X509_ACERT_get0_issuerName(const X509_ACERT *x);
 int X509_ACERT_set1_issuerName(X509_ACERT *x, const X509_NAME *name);</code></pre><p>The following macro has been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #define X509_NAME_hash(x) X509_NAME_hash_ex(x, NULL, NULL, NULL)</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_NAME_hash_ex()</b> returns a hash value of name <i>x</i> or 0 on failure, using any given library context <i>libctx</i> and property query <i>propq</i>. The <i>ok</i> result argument may be NULL or else is used to return 1 for success and 0 for failure. Failure may happen on malloc error or if no SHA1 implementation is available.</p>
<p><b>X509_NAME_hash()</b> returns a hash value of name <i>x</i> or 0 on failure, using the default library context and default property query.</p>
<p><b>X509_get_subject_name()</b> returns the subject name of certificate <i>x</i>. The returned value is an internal pointer which <b>MUST NOT</b> be freed. <i>x</i> <b>MUST NOT</b> be NULL.</p>
<p><b>X509_set_subject_name()</b> sets the issuer name of certificate <i>x</i> to <i>name</i>. The <i>name</i> parameter is copied internally and should be freed up when it is no longer needed.</p>
<p><b>X509_subject_name_hash()</b> returns a hash value of the subject name of certificate <i>x</i>.</p>
<p><b>X509_get_issuer_name()</b>, <b>X509_set_issuer_name()</b>, and <b>X509_issuer_name_hash()</b> are identical to <b>X509_get_subject_name()</b>, <b>X509_set_subject_name()</b>, and <b>X509_subject_name_hash()</b> except they relate to the issuer name of <i>x</i>.</p>
<p>Similarly <b>X509_REQ_get_subject_name()</b>, <b>X509_REQ_set_subject_name()</b>, <b>X509_ACERT_get0_issuerName()</b>, <b>X509_ACERT_set1_issuerName()</b>, <b>X509_CRL_get_issuer()</b> and <b>X509_CRL_set_issuer_name()</b> get or set the subject or issuer names of certificate requests of CRLs respectively.</p>
<p>Since attribute certificates do not have a subject name, only the issuer name can be set. For details on setting X509_ACERT holder identities, see <b>X509_ACERT_set0_holder_entityName</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>X509_get_subject_name()</b>, <b>X509_get_issuer_name()</b>, <b>X509_REQ_get_subject_name()</b> <b>X509_ACERT_get0_issuerName()</b> and <b>X509_CRL_get_issuer()</b> return an <b>X509_NAME</b> pointer.</p>
<p><b>X509_NAME_hash_ex()</b>, <b>X509_NAME_hash()</b>, <b>X509_subject_name_hash()</b> and <b>X509_issuer_name_hash()</b> return the first four bytes of the SHA1 hash value, converted to <b>unsigned long</b> in little endian order, or 0 on failure.</p>
<p><b>X509_set_subject_name()</b>, <b>X509_set_issuer_name()</b>, <b>X509_REQ_set_subject_name()</b>, <b>X509_ACERT_get0_issuerName()</b> and <b>X509_CRL_set_issuer_name()</b> return 1 for success and 0 for failure.</p> <h2>BUGS</h2>
<p>In case <b>X509_NAME_hash()</b>, <b>X509_subject_name_hash()</b>, or <b>X509_issuer_name_hash()</b> returns 0 it remains unclear if this is the real hash value or due to failure. Better use <b>X509_NAME_hash_ex()</b> instead.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>d2i_X509</b>(3) <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_REQ_get_subject_name()</b> is a function in OpenSSL 1.1.0 and a macro in earlier versions.</p>
<p><b>X509_CRL_get_issuer()</b> is a function in OpenSSL 1.1.0. It was previously added in OpenSSL 1.0.0 as a macro.</p>
<p><b>X509_NAME_hash()</b> was turned into a macro and deprecated in OpenSSL 3.0.</p>
<p><b>X509_ACERT_get0_issuerName()</b>, <b>X509_ACERT_set1_issuerName()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
