---
title: "X509_check_issued(3)"
name: "x509_check_issued"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_check_issued/"
description: "X509_check_issued, X509_check_akid – helper functions to check whether one certificate is a potential issuer of another certificate"
---

<p>X509_check_issued, X509_check_akid – helper functions to check whether one certificate is a potential issuer of another certificate</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509v3.h&gt;
 int X509_check_issued(const X509 *issuer, const X509 *subject);
 int X509_check_akid(const X509 *issuer, const AUTHORITY_KEYID *akid);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_check_issued()</b> checks if certificate <i>subject</i> was apparently issued using (CA) certificate <i>issuer</i>. It checks if the issuer field of <i>subject</i> equals the subject field of <i>issuer</i>. Moreover, it compares using <b>X509_check_akid()</b> all sub-fields of the <b>authorityKeyIdentifier</b> extension of <i>subject</i>, as far as present, with the respective <b>subjectKeyIdentifier</b>, serial number, and issuer fields of <i>issuer</i>, as far as present. It also checks if the <i>subject</i> signature algorithm matches the <i>issuer</i> public key algorithm and if any <b>keyUsage</b> field given in <i>issuer</i> allows certificate signing. It does not actually check the certificate signature. An error is returned if the <i>issuer</i> or the <i>subject</i> are incomplete certificates.</p>
<p><b>X509_check_akid()</b> is a more low-level function. It assumes that various internal fields of <i>issuer</i> have already been filled in, for instance by calling <b>X509_check_purpose</b>(3) with its <i>id</i> parameter being -1. It checks whether the fields of the subject certificate's authority key identifier <i>akid</i>, match the corresponding fields of the <i>issuer</i> certificate. In more detail: It returns <b>X509_V_OK</b> if <i>akid</i> is NULL (because this means no restriction) or all the following conditions are met:</p>
<ul> <li>if <i>akid</i> has the &quot;keyIdentifier&quot; field, its value matches the <b>subjectKeyIdentifier</b> (SKID) extension of <i>issuer</i> if present,</li> <li>if <i>akid</i> has the &quot;authorityCertSerialNumber&quot; field, its value equals the serial number of the <i>issuer</i> certificate, and</li> <li>if <i>akid</i> has the &quot;authorityCertIssuer&quot; field and its &quot;GeneralNames&quot; include at least one &quot;directoryName&quot;, the first such name equals the &quot;issuer&quot; field of the <i>issuer</i> certificate.</li>
</ul> <h2>RETURN VALUES</h2>
<p><b>X509_check_issued()</b> and <b>X509_check_akid()</b> return <b>X509_V_OK</b> if all checks are successful or some <b>X509_V_ERR*</b> constant indicating why the issuer does not match.</p> <h2>SEE ALSO</h2>
<p><b>X509_verify_cert</b>(3), <b>X509_verify</b>(3), <b>X509_check_ca</b>(3), <b>openssl-verify</b>(1), <b>X509_self_signed</b>(3), <b>X509_check_purpose</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_check_issued()</b> has had its arguments altered to be const in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
