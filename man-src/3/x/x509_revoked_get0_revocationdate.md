---
title: "X509_REVOKED_get0_revocationDate(3)"
name: "x509_revoked_get0_revocationdate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_revoked_get0_revocationdate/"
description: "X509_CRL_get0_by_serial, X509_CRL_get0_by_cert, X509_CRL_get_REVOKED, X509_REVOKED_get0_serialNumber, X509_REVOKED_get0_revocationDate, X509_REVOKED_set_serialNumber, X509_REVOKED_set_revocationDate, X509_CRL_add0_revoked, X509_CRL_sort – CRL revoked entry utility functions"
---

<p>X509_CRL_get0_by_serial, X509_CRL_get0_by_cert, X509_CRL_get_REVOKED, X509_REVOKED_get0_serialNumber, X509_REVOKED_get0_revocationDate, X509_REVOKED_set_serialNumber, X509_REVOKED_set_revocationDate, X509_CRL_add0_revoked, X509_CRL_sort - CRL revoked entry utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_CRL_get0_by_serial(X509_CRL *crl,
                             X509_REVOKED **ret, const ASN1_INTEGER *serial);
 int X509_CRL_get0_by_cert(X509_CRL *crl, X509_REVOKED **ret, const X509 *x);
 STACK_OF(X509_REVOKED) *X509_CRL_get_REVOKED(const X509_CRL *crl);
 const ASN1_INTEGER *X509_REVOKED_get0_serialNumber(const X509_REVOKED *r);
 const ASN1_TIME *X509_REVOKED_get0_revocationDate(const X509_REVOKED *r);
 int X509_REVOKED_set_serialNumber(X509_REVOKED *r, ASN1_INTEGER *serial);
 int X509_REVOKED_set_revocationDate(X509_REVOKED *r, ASN1_TIME *tm);
 int X509_CRL_add0_revoked(X509_CRL *crl, X509_REVOKED *rev);
 int X509_CRL_sort(X509_CRL *crl);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_CRL_get0_by_serial()</b> attempts to find a revoked entry in <i>crl</i> for serial number <i>serial</i>. If it is successful, it sets <i>*ret</i> to the internal pointer of the matching entry. As a result, <i>*ret</i> <b>MUST NOT</b> be freed after the call.</p>
<p><b>X509_CRL_get0_by_cert()</b> is similar to <b>X509_get0_by_serial()</b> except it looks for a revoked entry using the serial number of certificate <i>x</i>.</p>
<p><b>X509_CRL_get_REVOKED()</b> returns an internal pointer to a STACK of all revoked entries for <i>crl</i>.</p>
<p><b>X509_REVOKED_get0_serialNumber()</b> returns an internal pointer to the serial number of <i>r</i>.</p>
<p><b>X509_REVOKED_get0_revocationDate()</b> returns an internal pointer to the revocation date of <i>r</i>.</p>
<p><b>X509_REVOKED_set_serialNumber()</b> sets the serial number of <i>r</i> to <i>serial</i>. The supplied <i>serial</i> pointer is not used internally so it should be freed after use.</p>
<p><b>X509_REVOKED_set_revocationDate()</b> sets the revocation date of <i>r</i> to <i>tm</i>. The supplied <i>tm</i> pointer is not used internally so it should be freed after use.</p>
<p><b>X509_CRL_add0_revoked()</b> appends revoked entry <i>rev</i> to CRL <i>crl</i>. The pointer <i>rev</i> is used internally so it <b>MUST NOT</b> be freed after the call: it is freed when the parent CRL is freed.</p>
<p><b>X509_CRL_sort()</b> sorts the revoked entries of <i>crl</i> into ascending serial number order.</p> <h2>NOTES</h2>
<p>Applications can determine the number of revoked entries returned by <b>X509_CRL_get_REVOKED()</b> using <b>sk_X509_REVOKED_num()</b> and examine each one in turn using <b>sk_X509_REVOKED_value()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_CRL_get0_by_serial()</b> and <b>X509_CRL_get0_by_cert()</b> return 0 for failure, 1 on success except if the revoked entry has the reason &quot;removeFromCRL&quot; (8), in which case 2 is returned.</p>
<p><b>X509_CRL_get_REVOKED()</b> returns a STACK of revoked entries.</p>
<p><b>X509_REVOKED_get0_serialNumber()</b> returns an <b>ASN1_INTEGER</b> structure.</p>
<p><b>X509_REVOKED_get0_revocationDate()</b> returns an <b>ASN1_TIME</b> structure.</p>
<p><b>X509_REVOKED_set_serialNumber()</b>, <b>X509_REVOKED_set_revocationDate()</b>, <b>X509_CRL_add0_revoked()</b> and <b>X509_CRL_sort()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_get_version</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_CRL_get0_by_cert()</b> was constified in OpenSSL 4.0.</p>
<p><b>X509_CRL_get_REVOKED()</b> was constified in OpenSSL 4.0.</p>
<p>X509_CRL_get0_by_cert was constified in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
