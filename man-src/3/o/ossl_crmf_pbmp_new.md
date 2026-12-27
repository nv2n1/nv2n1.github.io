---
title: "OSSL_CRMF_pbmp_new(3)"
name: "ossl_crmf_pbmp_new"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_crmf_pbmp_new/"
description: "OSSL_CRMF_pbm_new, OSSL_CRMF_pbmp_new – functions for producing Password-Based MAC (PBM)"
---

<p>OSSL_CRMF_pbm_new, OSSL_CRMF_pbmp_new – functions for producing Password-Based MAC (PBM)</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crmf.h&gt;
 int OSSL_CRMF_pbm_new(OSSL_LIB_CTX *libctx, const char *propq,
                       const OSSL_CRMF_PBMPARAMETER *pbmp,
                       const unsigned char *msg, size_t msglen,
                       const unsigned char *sec, size_t seclen,
                       unsigned char **mac, size_t *maclen);
 OSSL_CRMF_PBMPARAMETER *OSSL_CRMF_pbmp_new(OSSL_LIB_CTX *libctx, size_t saltlen,
                                            int owfnid, size_t itercnt,
                                            int macnid);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_CRMF_pbm_new()</b> generates a PBM (Password-Based MAC) based on given PBM parameters <i>pbmp</i>, message <i>msg</i>, and secret <i>sec</i>, along with the respective lengths <i>msglen</i> and <i>seclen</i>. The optional library context <i>libctx</i> and <i>propq</i> parameters may be used to influence the selection of the MAC algorithm referenced in the <i>pbmp</i>; see &quot;ALGORITHM FETCHING&quot; in <b>crypto</b>(7) for further information. On success writes the address of the newly allocated MAC via the <i>mac</i> reference parameter and writes the length via the <i>maclen</i> reference parameter unless it its NULL.</p>
<p><b>OSSL_CRMF_pbmp_new()</b> initializes and returns a new <b>PBMParameter</b> structure with a new random salt of given length <i>saltlen</i>, OWF (one-way function) NID <i>owfnid</i>, OWF iteration count <i>itercnt</i>, and MAC NID <i>macnid</i>. The library context <i>libctx</i> parameter may be used to select the provider for the random number generation (DRBG) and may be NULL for the default.</p> <h2>NOTES</h2>
<p>The algorithms for the OWF (one-way function) and for the MAC (message authentication code) may be any with a NID defined in <i>&lt;openssl/objects.h&gt;</i>. For backward compatibility with RFC 4210, these should include NID_hmac_sha1.</p>
<p>RFC 4210 recommended that the salt SHOULD be at least 8 bytes (64 bits) long, where 16 bytes is common.</p>
<p>The iteration count must be at least 100, as stipulated by RFC 4211, and is limited to at most 100000 to avoid DoS through manipulated or otherwise malformed input. See RFC 9045 for currently suggested values.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_CRMF_pbm_new()</b> returns 1 on success, 0 on error.</p>
<p><b>OSSL_CRMF_pbmp_new()</b> returns a new and initialized OSSL_CRMF_PBMPARAMETER structure, or NULL on error.</p> <h2>EXAMPLES</h2>
<pre> OSSL_CRMF_PBMPARAMETER *pbm = NULL;
 unsigned char *msg = &quot;Hello&quot;;
 unsigned char *sec = &quot;SeCrEt&quot;;
 unsigned char *mac = NULL;
 size_t maclen;
 if ((pbm = OSSL_CRMF_pbmp_new(16, NID_sha256, 500, NID_hmac_sha1) == NULL))
     goto err;
 if (!OSSL_CRMF_pbm_new(pbm, msg, 5, sec, 6, &amp;mac, &amp;maclen))
     goto err;
</pre> <h2>SEE ALSO</h2>
<p>RFC 4211 section 4.4</p> <h2>HISTORY</h2>
<p>The OpenSSL CRMF support was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
