---
title: "EVP_PKEY_digestsign_supports_digest(3)"
name: "evp_pkey_digestsign_supports_digest"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_digestsign_supports_digest/"
description: "EVP_PKEY_digestsign_supports_digest – indicate support for signature digest"
---

<p>EVP_PKEY_digestsign_supports_digest – indicate support for signature digest</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_digestsign_supports_digest(EVP_PKEY *pkey, OSSL_LIB_CTX *libctx,
                                         const char *name, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_digestsign_supports_digest()</b> function queries whether the message digest <i>name</i> is supported for public key signature operations associated with key <i>pkey</i>. The query is done within an optional library context <i>libctx</i> and with an optional property query <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p>The <b>EVP_PKEY_digestsign_supports_digest()</b> function returns 1 if the message digest algorithm identified by <i>name</i> can be used for public key signature operations associated with key <i>pkey</i> and 0 if it cannot be used. It returns a negative value for failure.</p> <h2>SEE ALSO</h2>
<p><b>EVP_DigestSignInit_ex</b>(3),</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_digestsign_supports_digest()</b> function was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
