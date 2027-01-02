---
title: "jose_jwk(3)"
name: "jose_jwk"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jose_jwk/"
description: "jose_jwk – JSON Web Keys (RFC 7517)"
---

<p>jose_jwk – JSON Web Keys (RFC 7517)</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>bool jose_jwk_gen (jose_cfg_t *cfg, json_t *jwk) Generates a new JWK. bool jose_jwk_pub (jose_cfg_t *cfg, json_t *jwk) Removes all private key material from a JWK. bool jose_jwk_prm (jose_cfg_t *cfg, const json_t *jwk, bool req, const char *op) Determines if an operation is permitted for a JWK. json_t * jose_jwk_thp (jose_cfg_t *cfg, const json_t *jwk, const char *alg) Calculates the thumbprint of a JWK as a URL-safe Base64 encoded JSON string. size_t jose_jwk_thp_buf (jose_cfg_t *cfg, const json_t *jwk, const char *alg, uint8_t *thp, size_t len) Calculates the thumbprint of a JWK. json_t * jose_jwk_exc (jose_cfg_t *cfg, const json_t *prv, const json_t *pub) Perform a key exchange.</p><h2>Detailed Description</h2>
<p>JSON Web Keys (RFC 7517)</p>
<p>A JSON Web Key (JWS) is a standard data format for expresing cryptographic keys in JSON.</p>
<p><b>See also:</b></p>
<p>https://tools.ietf.org/html/rfc7517</p><p>https://tools.ietf.org/html/rfc7638</p> <h2>Function Documentation</h2> <h3>bool jose_jwk_gen (jose_cfg_t * cfg, json_t * jwk)</h3>
<p>Generates a new JWK. The JWK is generated using hints from the input in exactly the same format as you would find in the output. For example, the most common way to generate a key is to specify the algorithm you'd like to use the key with. For example (error handling omitted):</p>

<pre>json_t *gen(void) {
    json_auto_t *jwk = json_pack(&quot;{s:s}&quot;, &quot;alg&quot;, &quot;ES256&quot;);
    jose_jwk_gen(NULL, jwk);
    return json_incref(jwk);
}
</pre>
<p>This method is preferred because other metadata can be inferred from the algorithm name, such as the key usage. Additionally, the algorithm metadata can be used to automatically generate correct headers when creating signatures (JWS) or encryptions (JWE). Thus, you should always default to creating keys by their algorithm usage.</p>
<p>However, should your requirements differ, you can also generate a key using raw parameters (again, error handling omitted):</p>

<pre>json_t *gen(void) {
    json_auto_t *jwk = json_pack(&quot;{s:s,s:s}&quot;, &quot;kty&quot;, &quot;EC&quot;, &quot;crv&quot;, &quot;P-256&quot;);
    jose_jwk_gen(NULL, jwk);
    return json_incref(jwk);
}
json_t *gen(void) {
    json_auto_t *jwk = json_pack(&quot;{s:s,s:i}&quot;, &quot;kty&quot;, &quot;RSA&quot;, &quot;bits&quot;, 2048);
    jose_jwk_gen(NULL, jwk);
    return json_incref(jwk);
}
json_t *gen(void) {
    json_auto_t *jwk = json_pack(&quot;{s:s,s:i}&quot;, &quot;kty&quot;, &quot;oct&quot;, &quot;bytes&quot;, 32);
    jose_jwk_gen(NULL, jwk);
    return json_incref(jwk);
}
</pre>
<p>In this case, 'bits' and 'bytes' will be removed from the final output.</p>
<p><b>See also:</b></p>
<p>https://www.iana.org/assignments/jose/jose.xhtml#web-signature-encryption-algorithms</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jwk</i> The JWK to generate.</p>
<p><b>Returns:</b></p>
<p>On success, true. Otherwise, false.</p> <h3>bool jose_jwk_pub (jose_cfg_t * cfg, json_t * jwk)</h3>
<p>Removes all private key material from a JWK. In addition, this function will remove any key operations from the key_ops<b> JWK property (if present) that apply only to the private key.</b></p>
<p>This function should be used before exporting keys to third parties.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jwk</i> The JWK to remove private keys from.</p>
<p><b>Returns:</b></p>
<p>On success, true. Otherwise, false.</p> <h3>bool jose_jwk_prm (jose_cfg_t * cfg, const json_t * jwk, bool req, const char * op)</h3>
<p>Determines if an operation is permitted for a JWK. The operation to be confirmed (op<b>) is always specified according to the syntax of the 'key_ops' JWK property, even when the 'use' property is defined on the JWK.</b></p>
<p>This function has two modes of operation. If req<b> is false, then JWKs which do not have any key use metadata will be approved for this operation. However, if req</b> is true then this metadata will be required for approval.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jwk</i> The JWK from which to remove private keys.
<br/>
<i>req</i> Whether JWK key use metadata is required or not.
<br/>
<i>op</i> The opperation to seek approval for.</p>
<p><b>Returns:</b></p>
<p>When the JWK is approved, true. Otherwise, false.</p> <h3>json_t* jose_jwk_thp (jose_cfg_t * cfg, const json_t * jwk, const char * alg)</h3>
<p>Calculates the thumbprint of a JWK as a URL-safe Base64 encoded JSON string. This function is a thin wrapper around <b>jose_jwk_thp_buf()</b>.</p>
<p><b>See also:</b></p>
<p><b>jose_jwk_thp_buf()</b></p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jwk</i> The JWK to calculate the thumbprint for.
<br/>
<i>alg</i> The hash algorithm to use.</p>
<p><b>Returns:</b></p>
<p>On success, a newly-allocated JSON string. Otherwise, NULL.</p> <h3>size_t jose_jwk_thp_buf (jose_cfg_t * cfg, const json_t * jwk, const char * alg, uint8_t * thp, size_t len)</h3>
<p>Calculates the thumbprint of a JWK. This function calculates the thumbprint of a JWK according to the method defined by RFC 7638.</p>
<p>If thp<b> is NULL, this function returns the size of the buffer required for the thumbprint output.</b></p>
<p><b>See also:</b></p>
<p>https://tools.ietf.org/html/rfc7638</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jwk</i> The JWK to calculate the thumbprint for.
<br/>
<i>alg</i> The hash algorithm to use.
<br/>
<i>thp</i> The output hash buffer.
<br/>
<i>len</i> The size of the output hash buffer.</p>
<p><b>Returns:</b></p>
<p>On success, the number of bytes written. Otherwise, SIZE_MAX.</p> <h3>json_t* jose_jwk_exc (jose_cfg_t * cfg, const json_t * prv, const json_t * pub)</h3>
<p>Perform a key exchange. The only currently implemented algorithm is ECDH.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>prv</i> The private JWK.
<br/>
<i>pub</i> The public JWK.</p>
<p><b>Returns:</b></p>
<p>On success, the JWK result of the key exchange. Otherwise, NULL.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for José from the source code.</p>
