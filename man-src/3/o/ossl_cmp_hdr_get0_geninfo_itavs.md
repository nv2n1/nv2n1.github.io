---
title: "OSSL_CMP_HDR_get0_geninfo_ITAVs(3)"
name: "ossl_cmp_hdr_get0_geninfo_itavs"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_cmp_hdr_get0_geninfo_itavs/"
description: "OSSL_CMP_HDR_get0_transactionID, OSSL_CMP_HDR_get0_recipNonce, OSSL_CMP_HDR_get0_geninfo_ITAVs – functions manipulating CMP message headers"
---

<p>OSSL_CMP_HDR_get0_transactionID, OSSL_CMP_HDR_get0_recipNonce, OSSL_CMP_HDR_get0_geninfo_ITAVs – functions manipulating CMP message headers</p> <h2>SYNOPSIS</h2>
<pre><code>  #include &lt;openssl/cmp.h&gt;
  ASN1_OCTET_STRING *OSSL_CMP_HDR_get0_transactionID(const
                                                     OSSL_CMP_PKIHEADER *hdr);
  ASN1_OCTET_STRING *OSSL_CMP_HDR_get0_recipNonce(const
                                                  OSSL_CMP_PKIHEADER *hdr);
 STACK_OF(OSSL_CMP_ITAV)
     *OSSL_CMP_HDR_get0_geninfo_ITAVs(const OSSL_CMP_PKIHEADER *hdr);</code></pre><h2>DESCRIPTION</h2>
<p>OSSL_CMP_HDR_get0_transactionID returns the transaction ID of the given PKIHeader.</p>
<p>OSSL_CMP_HDR_get0_recipNonce returns the recipient nonce of the given PKIHeader.</p>
<p><b>OSSL_CMP_HDR_get0_geninfo_ITAVs()</b> returns the list of ITAVs in the generalInfo field of the given PKIHeader.</p> <h2>NOTES</h2>
<p>CMP is defined in RFC 9810.</p> <h2>RETURN VALUES</h2>
<p>The functions return the intended pointer value as described above or NULL if the respective entry does not exist and on error.</p> <h2>HISTORY</h2>
<p>The OpenSSL CMP support was added in OpenSSL 3.0.</p>
<p><b>OSSL_CMP_HDR_get0_geninfo_ITAVs()</b> was added in OpenSSL 3.3.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
