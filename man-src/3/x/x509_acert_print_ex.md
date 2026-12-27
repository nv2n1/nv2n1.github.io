---
title: "X509_ACERT_print_ex(3)"
name: "x509_acert_print_ex"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_acert_print_ex/"
description: "X509_ACERT_print_ex, X509_ACERT_print – X509_ACERT printing routines"
---

<p>X509_ACERT_print_ex, X509_ACERT_print – X509_ACERT printing routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_acert.h&gt;
 int X509_ACERT_print(BIO *bp, X509_ACERT *acert);
 int X509_ACERT_print_ex(BIO *bp, X509_ACERT *acert, unsigned long nmflags,
                         unsigned long cflag);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_ACERT_print_ex()</b> prints a human readable version of the attribute certificate <i>acert</i> to BIO <i>bp</i>.</p>
<p>The following data contained in the attribute certificate is printed in order:</p>
<dl> 
<dt>•</dt> 
<dd>The header text &quot;Attribute certificate:&quot; and &quot;Data:&quot; (X509_FLAG_NO_HEADER) <p>= item *</p> <p>The attribute certificate version number as defined by the standard, followed in parentheses by the value contained in the version field in hexadecimal notation. If the version number is not a valid value according to the specification, only the raw value is printed. See <b>X509_ACERT_get_version</b>(3) for details. (X509_FLAG_NO_VERSION)</p> <p>= item *</p> <p>The serial number of the attribute certificate (X509_FLAG_NO_SERIAL)</p> <p>= item *</p> <p>The identity of the holder of the attribute certificate. If the holder issuer name is present, the first GENERAL_NAME returned by <b>X509_ACERT_get0_holder_entityName()</b> is printed. If the holder baseCertificateId is present, the issuer name (printed with X509_NAME_print_ex) and serial number of the holder's certificate are displayed. (X509_FLAG_NO_SUBJECT)</p> <p>= item *</p> <p>The name of the attribute certificate issuer as returned from <b>X509_ACERT_get0_issuerName()</b> and printed using <b>X509_NAME_print_ex()</b>. (X509_FLAG_NO_ISSUER)</p> <p>= item *</p> <p>The period of validity between the times returned from <b>X509_ACERT_get0_notBefore()</b> and <b>X509_ACERT_get0_notAfter()</b>. The values are printed as a generalized times using <b>ASN1_GENERALIZEDTIME_print()</b>. (X509_FLAG_NO_VALIDITY)</p> <p>= item *</p> <p>The list of attributes contained in the attribute certificate. The attribute type is printed with <b>i2a_ASN1_OBJECT()</b>. String valued attributes are printed as raw string data. ASN1 encoded values are printed with <b>ASN1_parse_dump()</b>. (X509_FLAG_NO_ATTRIBUTES)</p> <p>= item *</p> <p>All X.509 extensions contained in the attribute certificate. (X509_FLAG_NO_EXTENSIONS)</p> <p>= item *</p> <p>The signature is printed with <b>X509_signature_print()</b>. (X509_FLAG_NO_SIGDUMP)</p> <p>If <i>cflag</i> is specifies as X509_FLAG_COMPAT, all of the above data in the attribute certificate will be printed.</p> <p>The <i>nmflags</i> flag determines the format used to output all fields printed using <b>X509_NAME_print_ex()</b>. See <b>X509_NAME_print_ex</b>(3) for details.</p> <p><b>X509_ACERT_print()</b> is equivalent to calling <b>X509_ACERT_print_ex()</b> with the <i>nmflags</i> and <i>cflags</i> set to XN_FLAG_COMPAT and X509_FLAG_COMPAT respectively.</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>X509_ACERT_print_ex()</b> <b>X509_ACERT_print()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>X509_NAME_print_ex</b>(3)</p> <h2>HISTORY</h2>
<p><b>X509_ACERT_print()</b> and <b>X509_ACERT_print_ex()</b> were added in OpenSSL 3.4.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
