---
title: "PKCS12_add_secret(3)"
name: "pkcs12_add_secret"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkcs12_add_secret/"
description: "PKCS12_add_cert, PKCS12_add_key, PKCS12_add_key_ex, PKCS12_add_secret – Add an object to a set of PKCS#12 safeBags"
---

<p>PKCS12_add_cert, PKCS12_add_key, PKCS12_add_key_ex, PKCS12_add_secret – Add an object to a set of PKCS#12 safeBags</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/pkcs12.h&gt;
 PKCS12_SAFEBAG *PKCS12_add_cert(STACK_OF(PKCS12_SAFEBAG) **pbags, X509 *cert);
 PKCS12_SAFEBAG *PKCS12_add_key(STACK_OF(PKCS12_SAFEBAG) **pbags,
                               EVP_PKEY *key, int key_usage, int iter,
                               int key_nid, const char *pass);
 PKCS12_SAFEBAG *PKCS12_add_key_ex(STACK_OF(PKCS12_SAFEBAG) **pbags,
                                   EVP_PKEY *key, int key_usage, int iter,
                                   int key_nid, const char *pass,
                                   OSSL_LIB_CTX *ctx, const char *propq);
 PKCS12_SAFEBAG *PKCS12_add_secret(STACK_OF(PKCS12_SAFEBAG) **pbags,
                                  int nid_type, const unsigned char *value, int len);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create a new <b>PKCS12_SAFEBAG</b> and add it to the set of safeBags in <i>pbags</i>.</p>
<p><b>PKCS12_add_cert()</b> creates a PKCS#12 certBag containing the supplied certificate and adds this to the set of PKCS#12 safeBags.</p>
<p><b>PKCS12_add_key()</b> creates a PKCS#12 keyBag (unencrypted) or a pkcs8shroudedKeyBag (encrypted) containing the supplied <b>EVP_PKEY</b> and adds this to the set of PKCS#12 safeBags. If <i>key_nid</i> is not -1 then the key is encrypted with the supplied algorithm, using <i>pass</i> as the passphrase and <i>iter</i> as the iteration count. If <i>iter</i> is zero then a default value for iteration count of 2048 is used.</p>
<p><b>PKCS12_add_key_ex()</b> is identical to <b>PKCS12_add_key()</b> but allows for a library context <i>ctx</i> and property query <i>propq</i> to be used to select algorithm implementations.</p>
<p><b>PKCS12_add_secret()</b> creates a PKCS#12 secretBag with an OID corresponding to the supplied <i>nid_type</i> containing the supplied value as an ASN1 octet string. This is then added to the set of PKCS#12 safeBags.</p> <h2>NOTES</h2>
<p>If a certificate contains an <i>alias</i> or a <i>keyid</i> then this will be used for the corresponding <b>friendlyName</b> or <b>localKeyID</b> in the PKCS12 structure.</p>
<p><b>PKCS12_add_key()</b> makes assumptions regarding the encoding of the given pass phrase. See <b>passphrase-encoding</b>(7) for more information.</p> <h2>RETURN VALUES</h2>
<p>A valid <b>PKCS12_SAFEBAG</b> structure or NULL if an error occurred.</p> <h2>CONFORMING TO</h2>
<p>IETF RFC 7292 (&lt;https://tools.ietf.org/html/rfc7292&gt;)</p> <h2>SEE ALSO</h2>
<p><b>PKCS12_create</b>(3)</p> <h2>HISTORY</h2>
<p><b>PKCS12_add_secret()</b> and <b>PKCS12_add_key_ex()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
