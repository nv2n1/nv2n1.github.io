---
title: "X509_SIG_getm(3)"
name: "x509_sig_getm"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_sig_getm/"
description: "X509_SIG_get0, X509_SIG_getm – DigestInfo functions"
---

<p>X509_SIG_get0, X509_SIG_getm – DigestInfo functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 void X509_SIG_get0(const X509_SIG *sig, const X509_ALGOR **palg,
                    const ASN1_OCTET_STRING **pdigest);
 void X509_SIG_getm(X509_SIG *sig, X509_ALGOR **palg,
                    ASN1_OCTET_STRING **pdigest);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_SIG_get0()</b> returns pointers to the algorithm identifier and digest value in <b>sig</b>. <b>X509_SIG_getm()</b> is identical to <b>X509_SIG_get0()</b> except the pointers returned are not constant and can be modified: for example to initialise them.</p> <h2>RETURN VALUES</h2>
<p><b>X509_SIG_get0()</b> and <b>X509_SIG_getm()</b> return no values.</p> <h2>SEE ALSO</h2>
<p><b>d2i_X509</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
