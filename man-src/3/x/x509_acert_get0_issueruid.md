---
title: "X509_ACERT_get0_issuerUID(3)"
name: "x509_acert_get0_issueruid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_get0_issueruid/"
description: "X509_get0_uids, X509_ACERT_get0_issuerUID – get certificate and attribute certificate unique identifiers"
---

<p>X509_get0_uids, X509_ACERT_get0_issuerUID – get certificate and attribute certificate unique identifiers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 void X509_get0_uids(const X509 *x, const ASN1_BIT_STRING **piuid,
                     const ASN1_BIT_STRING **psuid);
 #include &lt;openssl/x509_acert.h&gt;
 ASN1_BIT_STRING *X509_ACERT_get0_issuerUID(X509_ACERT *x);</code></pre><h2>DESCRIPTION</h2>
<p>X509_get0_uids() sets *piuid and *psuid to the issuer and subject unique identifiers of certificate x or NULL if the fields are not present.</p><p>X509_ACERT_get0_issuerUID() returns the issuer unique identifier of the attribute certificate x or NULL if the field is not present.</p><h2>NOTES</h2>
<p>The issuer and subject unique identifier fields are very rarely encountered in practice outside test cases.</p> <h2>RETURN VALUES</h2>
<p><b>X509_get0_uids()</b> does not return a value.</p>
<p><b>X509_ACERT_get0_issuerUID()</b> returns a unique identifier on success or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_get0_uids()</b> was added in OpenSSL 1.1.0.</p>
<p><b>X509_ACERT_get0_issuerUID()</b> was added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
