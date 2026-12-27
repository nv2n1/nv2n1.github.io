---
title: "X509_ACERT_get_version(3)"
name: "x509_acert_get_version"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_get_version/"
description: "X509_get_version, X509_set_version, X509_REQ_get_version, X509_REQ_set_version, X509_ACERT_get_version, X509_ACERT_set_version, X509_CRL_get_version, X509_CRL_set_version – get or set certificate, certificate request or CRL version"
---

<p>X509_get_version, X509_set_version, X509_REQ_get_version, X509_REQ_set_version, X509_ACERT_get_version, X509_ACERT_set_version, X509_CRL_get_version, X509_CRL_set_version – get or set certificate, certificate request or CRL version</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 long X509_get_version(const X509 *x);
 int X509_set_version(X509 *x, long version);
 long X509_REQ_get_version(const X509_REQ *req);
 int X509_REQ_set_version(X509_REQ *x, long version);
 long X509_CRL_get_version(const X509_CRL *crl);
 int X509_CRL_set_version(X509_CRL *x, long version);
 #include &lt;openssl/x509_acert.h&gt;
 int X509_ACERT_set_version(X509_ACERT *x, long version);
 long X509_ACERT_get_version(const X509_ACERT *x);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_get_version()</b> returns the numerical value of the version field of certificate <i>x</i>. These correspond to the constants <b>X509_VERSION_1</b>, <b>X509_VERSION_2</b>, and <b>X509_VERSION_3</b>. Note: the values of these constants are defined by standards (X.509 et al) to be one less than the certificate version. So <b>X509_VERSION_3</b> has value 2 and <b>X509_VERSION_1</b> has value 0.</p>
<p><b>X509_set_version()</b> sets the numerical value of the version field of certificate <i>x</i> to <i>version</i>.</p>
<p>Similarly <b>X509_REQ_get_version()</b>, <b>X509_REQ_set_version()</b>, <b>X509_ACERT_get_version()</b>, <b>X509_ACERT_set_version()</b>, <b>X509_CRL_get_version()</b> and <b>X509_CRL_set_version()</b> get and set the version number of certificate requests and CRLs. They use constants <b>X509_REQ_VERSION_1</b>, <b>X509_ACERT_VERSION_2</b>, <b>X509_CRL_VERSION_1</b>, and <b>X509_CRL_VERSION_2</b>.</p> <h2>NOTES</h2>
<p>The version field of certificates, certificate requests and CRLs has a DEFAULT value of <b>v1(0)</b> meaning the field should be omitted for version 1. This is handled transparently by these functions.</p> <h2>RETURN VALUES</h2>
<p><b>X509_get_version()</b>, <b>X509_REQ_get_version()</b> and <b>X509_CRL_get_version()</b> return the numerical value of the version field.</p>
<p><b>X509_set_version()</b>, <b>X509_REQ_set_version()</b> and <b>X509_CRL_set_version()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_get_version()</b>, <b>X509_REQ_get_version()</b> and <b>X509_CRL_get_version()</b> are functions in OpenSSL 1.1.0, in previous versions they were macros.</p>
<p><b>X509_ACERT_get_version()</b>, <b>X509_ACERT_set_version()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
