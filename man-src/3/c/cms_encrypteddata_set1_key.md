---
title: "CMS_EncryptedData_set1_key(3)"
name: "cms_encrypteddata_set1_key"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_encrypteddata_set1_key/"
description: "CMS_EncryptedData_set1_key – Sets the cipher and key for CMS EncryptedData"
---

<p>CMS_EncryptedData_set1_key – Sets the cipher and key for CMS EncryptedData</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_EncryptedData_set1_key(CMS_ContentInfo *cms, const EVP_CIPHER *ciph,
                                const unsigned char *key, size_t keylen);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_EncryptedData_set1_key()</b> takes in a <i>cms</i> EncryptedData object and sets the appropriate attributes to <i>ciph</i>, it makes a copy of the symmetric <i>key</i> of size <i>keylen</i>. AEAD cipher algorithms are not supported.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_EncryptedData_set1_key()</b> returns 0 if an error occurred otherwise returns 1.</p> <h2>SEE ALSO</h2>
<p><b>CMS_EncryptedData_encrypt</b>(3), <b>CMS_EncryptedData_decrypt</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
