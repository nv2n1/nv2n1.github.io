---
title: "CMS_decrypt_set1_pkey_and_peer(3)"
name: "cms_decrypt_set1_pkey_and_peer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_decrypt_set1_pkey_and_peer/"
description: "CMS_decrypt, CMS_decrypt_set1_pkey_and_peer, CMS_decrypt_set1_pkey, CMS_decrypt_set1_password – decrypt content from a CMS envelopedData structure"
---

<p>CMS_decrypt, CMS_decrypt_set1_pkey_and_peer, CMS_decrypt_set1_pkey, CMS_decrypt_set1_password – decrypt content from a CMS envelopedData structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_decrypt(CMS_ContentInfo *cms, EVP_PKEY *pkey, X509 *cert,
                 BIO *dcont, BIO *out, unsigned int flags);
 int CMS_decrypt_set1_pkey_and_peer(CMS_ContentInfo *cms,
                 EVP_PKEY *pk, X509 *cert, X509 *peer);
 int CMS_decrypt_set1_pkey(CMS_ContentInfo *cms, EVP_PKEY *pk, X509 *cert);
 int CMS_decrypt_set1_password(CMS_ContentInfo *cms,
                               unsigned char *pass, ossl_ssize_t passlen);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_decrypt()</b> extracts the decrypted content from a CMS EnvelopedData or AuthEnvelopedData structure. It uses <b>CMS_decrypt_set1_pkey()</b> to decrypt the content with the recipient private key <i>pkey</i> if <i>pkey</i> is not NULL. In this case, the associated certificate is recommended to provide in <i>cert</i> - see the NOTES below. <i>out</i> is a BIO to write the content to and <i>flags</i> is an optional set of flags. If <i>pkey</i> is NULL the function assumes that decryption was already done (e.g., using <b>CMS_decrypt_set1_pkey()</b> or <b>CMS_decrypt_set1_password()</b>) and just provides the content unless <i>cert</i>, <i>dcont</i>, and <i>out</i> are NULL as well. The <i>dcont</i> parameter is used in the rare case where the encrypted content is detached. It will normally be set to NULL.</p>
<p><b>CMS_decrypt_set1_pkey_and_peer()</b> decrypts the CMS_ContentInfo structure <i>cms</i> using the private key <i>pkey</i>, the corresponding certificate <i>cert</i>, which is recommended but may be NULL, and the (optional) originator certificate <i>peer</i>. On success, it also records in <i>cms</i> the decryption key <i>pkey</i>, and then should be followed by &quot;CMS_decrypt(cms, NULL, NULL, dcont, out, flags)&quot;. This call deallocates any decryption key stored in <i>cms</i>.</p>
<p><b>CMS_decrypt_set1_pkey()</b> is the same as <b>CMS_decrypt_set1_pkey_and_peer()</b> with <i>peer</i> being NULL.</p>
<p><b>CMS_decrypt_set1_password()</b> decrypts the CMS_ContentInfo structure <i>cms</i> using the secret <i>pass</i> of length <i>passlen</i>. On success, it also records in <i>cms</i> the decryption key used, and then should be followed by &quot;CMS_decrypt(cms, NULL, NULL, dcont, out, flags)&quot;. This call deallocates any decryption key stored in <i>cms</i>.</p> <h2>NOTES</h2>
<p>Although the recipients certificate is not needed to decrypt the data it is needed to locate the appropriate (of possible several) recipients in the CMS structure.</p>
<p>If <i>cert</i> is set to NULL all possible recipients are tried. This case however is problematic. To thwart the MMA attack (Bleichenbacher's attack on PKCS #1 v1.5 RSA padding) all recipients are tried whether they succeed or not. If no recipient succeeds then a random symmetric key is used to decrypt the content: this will typically output garbage and may (but is not guaranteed to) ultimately return a padding error only. If <b>CMS_decrypt()</b> just returned an error when all recipient encrypted keys failed to decrypt an attacker could use this in a timing attack. If the special flag <b>CMS_DEBUG_DECRYPT</b> is set then the above behaviour is modified and an error <b>is</b> returned if no recipient encrypted key can be decrypted <b>without</b> generating a random content encryption key. Applications should use this flag with <b>extreme caution</b> especially in automated gateways as it can leave them open to attack. See <b>EVP_PKEY_decrypt</b>(3) for more details.</p>
<p>It is possible to determine the correct recipient key by other means (for example looking them up in a database) and setting them in the CMS structure in advance using the CMS utility functions such as <b>CMS_set1_pkey()</b>, or use <b>CMS_decrypt_set1_password()</b> if the recipient has a symmetric key. In these cases both <i>cert</i> and <i>pkey</i> should be set to NULL.</p>
<p>To process KEKRecipientInfo types <b>CMS_set1_key()</b> or <b>CMS_RecipientInfo_set0_key()</b> and <b>CMS_RecipientInfo_decrypt()</b> should be called before <b>CMS_decrypt()</b> and <i>cert</i> and <i>pkey</i> set to NULL.</p>
<p>The following flags can be passed in the <i>flags</i> parameter.</p>
<p>If the <b>CMS_TEXT</b> flag is set MIME headers for type &quot;text/plain&quot; are deleted from the content. If the content is not of type &quot;text/plain&quot; then an error is returned.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_decrypt()</b>, <b>CMS_decrypt_set1_pkey_and_peer()</b>, <b>CMS_decrypt_set1_pkey()</b>, and <b>CMS_decrypt_set1_password()</b> return either 1 for success or 0 for failure. The error can be obtained from <b>ERR_get_error</b>(3).</p> <h2>BUGS</h2>
<p>The <b>set1_</b> part of these function names is misleading and should better read: <b>with_</b>.</p>
<p>The lack of single pass processing and the need to hold all data in memory as mentioned in <b>CMS_verify()</b> also applies to <b>CMS_decrypt()</b>.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p><b>CMS_decrypt_set1_pkey_and_peer()</b> and <b>CMS_decrypt_set1_password()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
