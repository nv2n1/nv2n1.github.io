---
title: "EVP_PKEY_get_default_digest_name(3)"
name: "evp_pkey_get_default_digest_name"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_get_default_digest_name/"
description: "EVP_PKEY_get_default_digest_nid, EVP_PKEY_get_default_digest_name – get default signature digest"
---

<p>EVP_PKEY_get_default_digest_nid, EVP_PKEY_get_default_digest_name – get default signature digest</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_get_default_digest_name(EVP_PKEY *pkey,
                                      char *mdname, size_t mdname_sz);
 int EVP_PKEY_get_default_digest_nid(EVP_PKEY *pkey, int *pnid);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_get_default_digest_name()</b> fills in the default message digest name for the public key signature operations associated with key <i>pkey</i> into <i>mdname</i>, up to at most <i>mdname_sz</i> bytes including the ending NUL byte. The name could be &quot;UNDEF&quot;, signifying that a digest must (for return value 2) or may (for return value 1) be left unspecified.</p>
<p><b>EVP_PKEY_get_default_digest_nid()</b> sets <i>pnid</i> to the default message digest NID for the public key signature operations associated with key <i>pkey</i>. Note that some signature algorithms (i.e. Ed25519 and Ed448) do not use a digest during signing. In this case <i>pnid</i> will be set to NID_undef. This function is only reliable for legacy keys; these keys have typically been created with <b>EVP_PKEY_assign_RSA</b>(3) or similar.</p> <h2>NOTES</h2>
<p>For all current standard OpenSSL public key algorithms SHA256 is returned.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_get_default_digest_name()</b> and <b>EVP_PKEY_get_default_digest_nid()</b> both return 1 if the message digest is advisory (that is other digests can be used) and 2 if it is mandatory (other digests can not be used). They return 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_digestsign_supports_digest</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_verify_recover</b>(3),</p> <h2>HISTORY</h2>
<p>This function was added in OpenSSL 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
