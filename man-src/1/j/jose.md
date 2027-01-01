---
title: "jose(1)"
name: "jose"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jose/"
description: "jose – Toolkit for performing JSON Object Signing and Encryption"
---

<p>jose – Toolkit for performing JSON Object Signing and Encryption</p> <h2>SYNOPSIS</h2>
<p>jose alg [-k KIND]</p><p>jose b64 dec -i B64 [-O BIN]</p><p>jose b64 enc -I BIN [-o B64]</p><p>jose jwe dec -i JWE [-I CT] -k JWK [-p] [-O PT]</p><p>jose jwe enc [-i JWE] -I PT -k JWK [-p] [-r RCP] [-o JWE] [-O CT] [-c]</p><p>jose jwe fmt -i JWE [-I CT] [-o JWE] [-O CT] [-c]</p><p>jose jwk exc [-i JWK] -l JWK -r JWK [-o JWK]</p><p>jose jwk gen -i JWK [-o JWK]</p><p>jose jwk pub -i JWK [-o JWK]</p><p>jose jwk thp -i JWK [-a ALG] [-o THP]</p><p>jose jwk use -i JWK [-a] [-r] -u OP</p><p>jose jws fmt -i JWS [-I PAY] [-o JWS] [-O PAY] [-c]</p><p>jose jws sig [-i JWS] [-I PAY] [-s SIG] -k JWK [-o JWS] [-O PAY] [-c]</p><p>jose jws ver -i JWS [-I PAY] -k JWK [-O PAY] [-a]</p><h2>OVERVIEW</h2>
<p>José is a C-language implementation of the Javascript Object Signing and Encryption standards. Specifically, José aims towards implementing the following standards:</p>

<p>•RFC 7515 - JSON Web Signature (JWS)</p>

<p>•RFC 7516 - JSON Web Encryption (JWE)</p>

<p>•RFC 7517 - JSON Web Key (JWK)</p>

<p>•RFC 7518 - JSON Web Algorithms (JWA)</p>

<p>•RFC 7519 - JSON Web Token (JWT)</p>

<p>•RFC 7520 - Examples of Protecting Content Using JOSE</p>

<p>•RFC 7638 - JSON Web Key (JWK) Thumbprint</p>
<p>The José command line utility provides facilities for the following:</p>

<p>•URL-safe Base64 Encoding &amp; Decoding</p>

<p>•Key Generation and Management</p>

<p>•Encryption &amp; Decryption</p>

<p>•Signing &amp; Verification</p> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>jose-alg</b><i>(1)</i><b> &lt;jose-alg.1.adoc&gt;,</b> <b></b><i></i><b>jose-b64-dec</b><i>(1)</i><b> &lt;jose-b64-dec.1.adoc&gt;,</b> <b></b><i></i><b>jose-b64-enc</b><i>(1)</i><b> &lt;jose-b64-enc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-dec</b><i>(1)</i><b> &lt;jose-jwe-dec.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-enc</b><i>(1)</i><b> &lt;jose-jwe-enc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwe-fmt</b><i>(1)</i><b> &lt;jose-jwe-fmt.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-exc</b><i>(1)</i><b> &lt;jose-jwk-exc.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-gen</b><i>(1)</i><b> &lt;jose-jwk-gen.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-pub</b><i>(1)</i><b> &lt;jose-jwk-pub.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-thp</b><i>(1)</i><b> &lt;jose-jwk-thp.1.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-use</b><i>(1)</i><b> &lt;jose-jwk-use.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-fmt</b><i>(1)</i><b> &lt;jose-jws-fmt.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-sig</b><i>(1)</i><b> &lt;jose-jws-sig.1.adoc&gt;,</b> <b></b><i></i><b>jose-jws-ver</b><i>(1)</i><b> &lt;jose-jws-ver.1.adoc&gt;</b></p>
