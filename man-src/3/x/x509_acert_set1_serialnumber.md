---
title: "X509_ACERT_set1_serialNumber(3)"
name: "x509_acert_set1_serialnumber"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_set1_serialnumber/"
description: "X509_get_serialNumber, X509_get0_serialNumber, X509_set_serialNumber, X509_ACERT_get0_serialNumber, X509_ACERT_set1_serialNumber – get or set certificate serial number"
---

<p>X509_get_serialNumber, X509_get0_serialNumber, X509_set_serialNumber, X509_ACERT_get0_serialNumber, X509_ACERT_set1_serialNumber – get or set certificate serial number</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 ASN1_INTEGER *X509_get_serialNumber(X509 *x);
 const ASN1_INTEGER *X509_get0_serialNumber(const X509 *x);
 int X509_set_serialNumber(X509 *x, ASN1_INTEGER *serial);
 #include &lt;openssl/x509_acert.h&gt;
 ASN1_INTEGER *X509_ACERT_get0_serialNumber(X509_ACERT *x);
 int X509_ACERT_set1_serialNumber(X509_ACERT *x, ASN1_INTEGER *serial);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_get_serialNumber()</b> returns the serial number of certificate <b>x</b> as an <b>ASN1_INTEGER</b> structure which can be examined or initialised. The value returned is an internal pointer which <b>MUST NOT</b> be freed up after the call.</p>
<p><b>X509_get0_serialNumber()</b> is the same as <b>X509_get_serialNumber()</b> except it accepts a const parameter and returns a const result.</p>
<p><b>X509_set_serialNumber()</b> sets the serial number of certificate <b>x</b> to <b>serial</b>. A copy of the serial number is used internally so <b>serial</b> should be freed up after use.</p>
<p><b>X509_ACERT_get0_serialNumber()</b> performs the same operation as <b>X509_get_serialNumber()</b> for attribute certificates.</p>
<p><b>X509_ACERT_set1_serialNumber()</b> performs the same operation as <b>X509_set_serialNumber()</b> for attribute certificates.</p> <h2>RETURN VALUES</h2>
<p><b>X509_get_serialNumber()</b>, <b>X509_get0_serialNumber()</b> and <b>X509_ACERT_get0_serialNumber()</b> return a pointer to an <b>ASN1_INTEGER</b> structure.</p>
<p><b>X509_set_serialNumber()</b> and <b>X509_ACERT_set1_serialNumber()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3), <b>ERR_get_error</b>(3), <b>X509_CRL_get0_by_serial</b>(3), <b>X509_get0_signature</b>(3), <b>X509_get_ext_d2i</b>(3), <b>X509_get_extension_flags</b>(3), <b>X509_get_pubkey</b>(3), <b>X509_get_subject_name</b>(3), <b>X509_NAME_add_entry_by_txt</b>(3), <b>X509_NAME_ENTRY_get_object</b>(3), <b>X509_NAME_get_index_by_NID</b>(3), <b>X509_NAME_print_ex</b>(3), <b>X509_new</b>(3), <b>X509_sign</b>(3), <b>X509V3_get_d2i</b>(3), <b>X509_verify_cert</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>X509_get_serialNumber()</b> and <b>X509_set_serialNumber()</b> functions are available in all versions of OpenSSL. The <b>X509_get0_serialNumber()</b> function was added in OpenSSL 1.1.0. The <b>X509_ACERT_get0_serialNumber()</b> and <b>X509_ACERT_set1_serialNumber()</b> functions were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
