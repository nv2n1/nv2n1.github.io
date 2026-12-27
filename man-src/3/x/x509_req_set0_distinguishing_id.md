---
title: "X509_REQ_set0_distinguishing_id(3)"
name: "x509_req_set0_distinguishing_id"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_req_set0_distinguishing_id/"
description: "X509_get0_distinguishing_id, X509_set0_distinguishing_id, X509_REQ_get0_distinguishing_id, X509_REQ_set0_distinguishing_id – get or set the Distinguishing ID for certificate operations"
---

<p>X509_get0_distinguishing_id, X509_set0_distinguishing_id, X509_REQ_get0_distinguishing_id, X509_REQ_set0_distinguishing_id – get or set the Distinguishing ID for certificate operations</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 const ASN1_OCTET_STRING *X509_get0_distinguishing_id(const X509 *x);
 void X509_set0_distinguishing_id(X509 *x, ASN1_OCTET_STRING *distid);
 ASN1_OCTET_STRING *X509_REQ_get0_distinguishing_id(X509_REQ *x);
 void X509_REQ_set0_distinguishing_id(X509_REQ *x, ASN1_OCTET_STRING *distid);</code></pre><h2>DESCRIPTION</h2>
<p>The Distinguishing ID is defined in FIPS 196 as follows:</p>
<dl> 
<dt><i>Distinguishing identifier</i></dt> 
<dd>Information which unambiguously distinguishes an entity in the authentication process.</dd>
</dl>
<p>The SM2 signature algorithm requires a Distinguishing ID value when generating and verifying a signature, but the Ddistinguishing ID may also find other uses. In the context of SM2, the Distinguishing ID is often referred to as the &quot;SM2 ID&quot;.</p>
<p>For the purpose off verifying a certificate or a certification request, a Distinguishing ID may be attached to it, so functions like <b>X509_verify</b>(3) or <b>X509_REQ_verify</b>(3) have easy access to that identity for signature verification.</p>
<p><b>X509_get0_distinguishing_id()</b> gets the Distinguishing ID value of a certificate <b>x</b> by returning an <b>ASN1_OCTET_STRING</b> object which should not be freed by the caller.</p>
<p><b>X509_set0_distinguishing_id()</b> assigns <b>distid</b> to the certificate <b>x</b>. Calling this function transfers the memory management of the value to the X509 object, and therefore the value that has been passed in should not be freed by the caller after this function has been called.</p>
<p><b>X509_REQ_get0_distinguishing_id()</b> and <b>X509_REQ_set0_distinguishing_id()</b> have the same functionality as <b>X509_get0_distinguishing_id()</b> and <b>X509_set0_distinguishing_id()</b> except that they deal with <b>X509_REQ</b> objects instead of <b>X509</b>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_set0_distinguishing_id()</b> and <b>X509_REQ_set0_distinguishing_id()</b> do not return a value.</p> <h2>SEE ALSO</h2>
<p><b>X509_verify</b>(3), <b>SM2</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
