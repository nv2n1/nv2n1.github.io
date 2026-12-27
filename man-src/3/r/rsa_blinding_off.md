---
title: "RSA_blinding_off(3)"
name: "rsa_blinding_off"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_blinding_off/"
description: "RSA_blinding_on, RSA_blinding_off – protect the RSA operation from timing attacks"
---

<p>RSA_blinding_on, RSA_blinding_off – protect the RSA operation from timing attacks</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int RSA_blinding_on(RSA *rsa, BN_CTX *ctx);
 void RSA_blinding_off(RSA *rsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated.</p>
<p>RSA is vulnerable to timing attacks. In a setup where attackers can measure the time of RSA decryption or signature operations, blinding must be used to protect the RSA operation from that attack.</p>
<p><b>RSA_blinding_on()</b> turns blinding on for key <b>rsa</b> and generates a random blinding factor. <b>ctx</b> is <b>NULL</b> or a preallocated and initialized <b>BN_CTX</b>.</p>
<p><b>RSA_blinding_off()</b> turns blinding off and frees the memory used for the blinding factor.</p> <h2>RETURN VALUES</h2>
<p><b>RSA_blinding_on()</b> returns 1 on success, and 0 if an error occurred.</p>
<p><b>RSA_blinding_off()</b> returns no value.</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
