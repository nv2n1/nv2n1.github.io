---
title: "X509_issuer_and_serial_cmp(3)"
name: "x509_issuer_and_serial_cmp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_issuer_and_serial_cmp/"
description: "X509_cmp, X509_NAME_cmp, X509_issuer_and_serial_cmp, X509_issuer_name_cmp, X509_subject_name_cmp, X509_CRL_cmp, X509_CRL_match – compare X509 certificates and related values"
---

<p>X509_cmp, X509_NAME_cmp, X509_issuer_and_serial_cmp, X509_issuer_name_cmp, X509_subject_name_cmp, X509_CRL_cmp, X509_CRL_match – compare X509 certificates and related values</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_cmp(const X509 *a, const X509 *b);
 int X509_NAME_cmp(const X509_NAME *a, const X509_NAME *b);
 int X509_issuer_and_serial_cmp(const X509 *a, const X509 *b);
 int X509_issuer_name_cmp(const X509 *a, const X509 *b);
 int X509_subject_name_cmp(const X509 *a, const X509 *b);
 int X509_CRL_cmp(const X509_CRL *a, const X509_CRL *b);
 int X509_CRL_match(const X509_CRL *a, const X509_CRL *b);</code></pre><h2>DESCRIPTION</h2>
<p>This set of functions are used to compare X509 objects, including X509 certificates, X509 CRL objects and various values in an X509 certificate.</p>
<p>The <b>X509_cmp()</b> function compares two <b>X509</b> objects indicated by parameters <i>a</i> and <i>b</i>. The comparison is based on the <b>memcmp</b> result of the hash values of two <b>X509</b> objects and the canonical (DER) encoding values.</p>
<p>The <b>X509_NAME_cmp()</b> function compares two <b>X509_NAME</b> objects indicated by parameters <i>a</i> and <i>b</i>, any of which may be NULL. The comparison is based on the <b>memcmp</b> result of the canonical (DER) encoding values of the two objects using <b>i2d_X509_NAME</b>(3). This procedure adheres to the matching rules for Distinguished Names (DN) given in RFC 4517 section 4.2.15 and RFC 5280 section 7.1. In particular, the order of Relative Distinguished Names (RDNs) is relevant. On the other hand, if an RDN is multi-valued, i.e., it contains a set of AttributeValueAssertions (AVAs), its members are effectively not ordered.</p>
<p>The <b>X509_issuer_and_serial_cmp()</b> function compares the serial number and issuer values in the given <b>X509</b> objects <i>a</i> and <i>b</i>.</p>
<p>The <b>X509_issuer_name_cmp()</b>, <b>X509_subject_name_cmp()</b> and <b>X509_CRL_cmp()</b> functions are effectively wrappers of the <b>X509_NAME_cmp()</b> function. These functions compare issuer names and subject names of the objects, or issuers of <b>X509_CRL</b> objects, respectively.</p>
<p>The <b>X509_CRL_match()</b> function compares two <b>X509_CRL</b> objects. Unlike the <b>X509_CRL_cmp()</b> function, this function compares the whole CRL content instead of just the issuer name.</p> <h2>RETURN VALUES</h2>
<p>The <b>X509</b> comparison functions return <b>-1</b>, <b>0</b>, or <b>1</b> if object <i>a</i> is found to be less than, to match, or be greater than object <i>b</i>, respectively.</p>
<p><b>X509_NAME_cmp()</b>, <b>X509_issuer_and_serial_cmp()</b>, <b>X509_issuer_name_cmp()</b>, <b>X509_subject_name_cmp()</b>, <b>X509_CRL_cmp()</b>, and <b>X509_CRL_match()</b> may return <b>-2</b> to indicate an error.</p> <h2>NOTES</h2>
<p>These functions in fact utilize the underlying <b>memcmp</b> of the C library to do the comparison job. Data to be compared varies from DER encoding data, hash value or <b>ASN1_STRING</b>. The sign of the comparison can be used to order the objects but it does not have a special meaning in some cases.</p>
<p><b>X509_NAME_cmp()</b> and wrappers utilize the value <b>-2</b> to indicate errors in some circumstances, which could cause confusion for the applications.</p> <h2>SEE ALSO</h2>
<p><b>i2d_X509_NAME</b>(3), <b>i2d_X509</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
