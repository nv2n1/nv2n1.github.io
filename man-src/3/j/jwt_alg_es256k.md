---
title: "JWT_ALG_ES256K(3)"
name: "jwt_alg_es256k"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_alg_es256k/"
description: "jwt_alg_grp – Algorithms"
---

<p>jwt_alg_grp – Algorithms</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum jwt_alg_t { JWT_ALG_NONE = 0, JWT_ALG_HS256, JWT_ALG_HS384, JWT_ALG_HS512, JWT_ALG_RS256, JWT_ALG_RS384, JWT_ALG_RS512, JWT_ALG_ES256, JWT_ALG_ES384, JWT_ALG_ES512, JWT_ALG_PS256, JWT_ALG_PS384, JWT_ALG_PS512, JWT_ALG_ES256K, JWT_ALG_EDDSA, JWT_ALG_INVAL } JWT algorithm types.</p><h3>Functions</h3><pre><code>jwt_alg_t jwt_get_alg (const jwt_t *jwt)
const char * jwt_alg_str (jwt_alg_t alg)
jwt_alg_t jwt_str_alg (const char *alg)</code></pre><h2>Detailed Description</h2>
<p>Utility functions to convert between string and type for alg</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>jwt_alg_t</b></h3>
<p>JWT algorithm types. These are the supported algorithm types for LibJWT.</p>

<p>RFC-7518 Sec 3.1</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWT_ALG_NONE </i></b></dt> 
<dd>No signature</dd> 
<dt><b><i>JWT_ALG_HS256 </i></b></dt> 
<dd>HMAC using SHA-256</dd> 
<dt><b><i>JWT_ALG_HS384 </i></b></dt> 
<dd>HMAC using SHA-384</dd> 
<dt><b><i>JWT_ALG_HS512 </i></b></dt> 
<dd>HMAC using SHA-512</dd> 
<dt><b><i>JWT_ALG_RS256 </i></b></dt> 
<dd>RSASSA-PKCS1-v1_5 using SHA-256</dd> 
<dt><b><i>JWT_ALG_RS384 </i></b></dt> 
<dd>RSASSA-PKCS1-v1_5 using SHA-384</dd> 
<dt><b><i>JWT_ALG_RS512 </i></b></dt> 
<dd>RSASSA-PKCS1-v1_5 using SHA-512</dd> 
<dt><b><i>JWT_ALG_ES256 </i></b></dt> 
<dd>ECDSA using P-256 and SHA-256</dd> 
<dt><b><i>JWT_ALG_ES384 </i></b></dt> 
<dd>ECDSA using P-384 and SHA-384</dd> 
<dt><b><i>JWT_ALG_ES512 </i></b></dt> 
<dd>ECDSA using P-521 and SHA-512</dd> 
<dt><b><i>JWT_ALG_PS256 </i></b></dt> 
<dd>RSASSA-PSS using SHA-256 and MGF1 with SHA-256</dd> 
<dt><b><i>JWT_ALG_PS384 </i></b></dt> 
<dd>RSASSA-PSS using SHA-384 and MGF1 with SHA-384</dd> 
<dt><b><i>JWT_ALG_PS512 </i></b></dt> 
<dd>RSASSA-PSS using SHA-512 and MGF1 with SHA-512</dd> 
<dt><b><i>JWT_ALG_ES256K </i></b></dt> 
<dd>ECDSA using secp256k1 and SHA-256</dd> 
<dt><b><i>JWT_ALG_EDDSA </i></b></dt> 
<dd>EdDSA using Ed25519</dd> 
<dt><b><i>JWT_ALG_INVAL </i></b></dt> 
<dd>An invalid algorithm from the caller or the token</dd>
</dl> <h2>Function Documentation</h2> <h3>const char * jwt_alg_str (<b>jwt_alg_t</b> alg)</h3>
<p>Convert alg type to it's string representation.</p>

<p>Returns a string that matches the alg type provided.</p>

<p><b>Parameters</b></p>
<p><i>alg</i> A valid <b>jwt_alg_t</b> specifier.</p>
<p><b>Returns</b></p>
<p>Returns a string (e.g. &quot;RS256&quot;) matching the alg or NULL for invalid alg.</p> <h3><b>jwt_alg_t</b> jwt_get_alg (const <b>jwt_t</b> * jwt)</h3>
<p>Get the <b>jwt_alg_t</b> set for this JWT object.</p>

<p>Returns the <b>jwt_alg_t</b> type for this JWT object.</p>

<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a JWT object.</p>
<p><b>Returns</b></p>
<p>Returns a <b>jwt_alg_t</b> type for this object.</p> <h3><b>jwt_alg_t</b> jwt_str_alg (const char * alg)</h3>
<p>Convert alg string to type.</p>

<p>Returns an alg type based on the string representation.</p>

<p>RFC-7518 Sec 3.1</p>

<p><b>Parameters</b></p>
<p><i>alg</i> A valid string for algorithm type (e.g. &quot;RS256&quot;).</p>
<p><b>Returns</b></p>
<p>Returns a <b>jwt_alg_t</b> matching the string or <b>JWT_ALG_INVAL</b> if no matches were found.</p>
<p><b>Note</b></p>
<p>This only works for algorithms that LibJWT supports or knows about.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
