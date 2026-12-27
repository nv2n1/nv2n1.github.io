---
title: "PKCS12_add_safes_ex(3)"
name: "pkcs12_add_safes_ex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_add_safes_ex/"
description: "PKCS12_add_safe, PKCS12_add_safe_ex, PKCS12_add_safes, PKCS12_add_safes_ex – Create and add objects to a PKCS#12 structure"
---

<p>PKCS12_add_safe, PKCS12_add_safe_ex, PKCS12_add_safes, PKCS12_add_safes_ex – Create and add objects to a PKCS#12 structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 int PKCS12_add_safe(STACK_OF(PKCS7) **psafes, STACK_OF(PKCS12_SAFEBAG) *bags,
                    int safe_nid, int iter, const char *pass);
 int PKCS12_add_safe_ex(STACK_OF(PKCS7) **psafes, STACK_OF(PKCS12_SAFEBAG) *bags,
                        int safe_nid, int iter, const char *pass,
                        OSSL_LIB_CTX *ctx, const char *propq);
 PKCS12 *PKCS12_add_safes(STACK_OF(PKCS7) *safes, int p7_nid);
 PKCS12 *PKCS12_add_safes_ex(STACK_OF(PKCS7) *safes, int p7_nid,
                             OSSL_LIB_CTX *ctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>PKCS12_add_safe()</b> creates a new PKCS7 contentInfo containing the supplied <b>PKCS12_SAFEBAG</b>s and adds this to a set of PKCS7 contentInfos. Its type depends on the value of <b>safe_nid</b>:</p>
<ul> <li>If <i>safe_nid</i> is -1, a plain PKCS7 <i>data</i> contentInfo is created.</li> <li>If <i>safe_nid</i> is a valid PBE algorithm NID, a PKCS7 <b>encryptedData</b> contentInfo is created. The algorithm uses <i>pass</i> as the passphrase and <i>iter</i> as the iteration count. If <i>iter</i> is zero then a default value for iteration count of 2048 is used.</li> <li>If <i>safe_nid</i> is 0, a PKCS7 <b>encryptedData</b> contentInfo is created using a default encryption algorithm, currently <b>NID_pbe_WithSHA1And3_Key_TripleDES_CBC</b>.</li>
</ul>
<p><b>PKCS12_add_safe_ex()</b> is identical to <b>PKCS12_add_safe()</b> but allows for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p>
<p><b>PKCS12_add_safes()</b> creates a <b>PKCS12</b> structure containing the supplied set of PKCS7 contentInfos. The <i>safes</i> are enclosed first within a PKCS7 contentInfo of type <i>p7_nid</i>. Currently the only supported type is <b>NID_pkcs7_data</b>.</p>
<p><b>PKCS12_add_safes_ex()</b> is identical to <b>PKCS12_add_safes()</b> but allows for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p> <h2>NOTES</h2>
<p><b>PKCS12_add_safe()</b> makes assumptions regarding the encoding of the given pass phrase. See <b>passphrase-encoding</b>(7) for more information.</p> <h2>RETURN VALUES</h2>
<p><b>PKCS12_add_safe()</b> returns a value of 1 indicating success or 0 for failure.</p>
<p><b>PKCS12_add_safes()</b> returns a valid <b>PKCS12</b> structure or NULL if an error occurred.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 7292 (&lt;https://tools.ietf.org/html/rfc7292&gt;)</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_create</b>(3)</p> <h2>HISTORY</h2>
<p><b>PKCS12_add_safe_ex()</b> and <b>PKCS12_add_safes_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
