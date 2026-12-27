---
title: "X509_REQ_check_private_key(3)"
name: "x509_req_check_private_key"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_req_check_private_key/"
description: "X509_check_private_key, X509_REQ_check_private_key – check the consistency of a private key with the public key in an X509 certificate or certificate request"
---

<p>X509_check_private_key, X509_REQ_check_private_key – check the consistency of a private key with the public key in an X509 certificate or certificate request</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509.h&gt;
 int X509_check_private_key(const X509 *cert, EVP_PKEY *pkey);
 int X509_REQ_check_private_key(X509_REQ *req, EVP_PKEY *pkey);</code></pre><h2>DESCRIPTION</h2>
<p><b>X509_check_private_key()</b> function checks the consistency of private key <i>pkey</i> with the public key in <i>cert</i>.</p>
<p><b>X509_REQ_check_private_key()</b> is equivalent to <b>X509_check_private_key()</b> except that <i>req</i> represents a certificate request of structure <b>X509_REQ</b>.</p> <h2>RETURN VALUES</h2>
<p><b>X509_check_private_key()</b> and <b>X509_REQ_check_private_key()</b> return 1 if the keys match each other, and 0 if not.</p>
<p>If the key is invalid or an error occurred, the reason code can be obtained using <b>ERR_get_error</b>(3).</p> <h2>BUGS</h2>
<p>The <b>X509_check_private_key()</b> and <b>X509_REQ_check_private_key()</b> functions do not check if <i>pkey</i> itself is indeed a private key or not. They merely compare the public materials (e.g., exponent and modulus of an RSA key) and/or key parameters (e.g. EC params of an EC key) of a key pair. So they also return success if <i>pkey</i> is a matching public key.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
