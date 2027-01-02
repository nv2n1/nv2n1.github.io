---
title: "jose_jws(3)"
name: "jose_jws"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jose_jws/"
description: "jose_jws – JSON Web Signature (RFC 7515)"
---

<p>jose_jws – JSON Web Signature (RFC 7515)</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>json_t * jose_jws_hdr (const json_t *sig) Merges the JOSE headers of a JWS signature object. bool jose_jws_sig (jose_cfg_t *cfg, json_t *jws, json_t *sig, const json_t *jwk) Creates one or more signatures in a JWS object. jose_io_t * jose_jws_sig_io (jose_cfg_t *cfg, json_t *jws, json_t *sig, const json_t *jwk) Creates one or more signatures in a JWS object using streaming. bool jose_jws_ver (jose_cfg_t *cfg, const json_t *jws, const json_t *sig, const json_t *jwk, bool all) Verifies signatures of one or more JWKs in a JWS object. jose_io_t * jose_jws_ver_io (jose_cfg_t *cfg, const json_t *jws, const json_t *sig, const json_t *jwk, bool all) Verifies signatures of one or more JWKs in a JWS object using streaming.</p><h2>Detailed Description</h2>
<p>JSON Web Signature (RFC 7515)</p>
<p>JSON Web Token (RFC 7519)</p>
<p>A JSON Web Signature (JWS) is a standard data format for expresing cryptographic signatures in JSON. The signatures are produced using a JSON Web Key (JWK).</p>
<p>For example, to create a simple signature of a string using a JWK (error handling omitted):</p>

<pre>json_t *sig(const char *str, const json_t *jwk) {
    json_auto_t *jws = json_pack(&quot;{s:o}&quot;, &quot;payload&quot;,
                                 jose_b64_enc(str, strlen(str)));
    jose_jws_sig(NULL, jws, NULL, jwk);
    return json_incref(jws);
}
</pre>
<p>Likewise, to verify this signature (again, error handling omitted):</p>

<pre>char *ver(const json_t *jws, const json_t *jwk) {
    char *str = NULL;
    size_t len = 0;
    if (!jose_jws_ver(NULL, jws, NULL, jwk))
        return NULL;
    len = jose_b64_dec(json_object_get(jws, &quot;payload&quot;), NULL, 0);
    str = calloc(1, len + 1);
    jose_b64_dec(json_object_get(jws, &quot;payload&quot;), str, len);
    return str;
}
</pre>
<p><b>See also:</b></p>
<p>https://tools.ietf.org/html/rfc7515</p>
<p>A JSON Web Token (JWT) is a standard data format for expresing claims transferred between to parties in JSON. The JWT is wrapped in any number of Signatures (JWS) or Encryptions (JWE).</p>
<p><b>See also:</b></p>
<p>https://tools.ietf.org/html/rfc7515</p> <h2>Function Documentation</h2> <h3>json_t* jose_jws_hdr (const json_t * sig)</h3>
<p>Merges the JOSE headers of a JWS signature object.</p>
<p><b>Parameters:</b></p>
<p><i>sig</i> A JWS signature object.</p>
<p><b>Returns:</b></p>
<p>The newly allocated JOSE header.</p> <h3>bool jose_jws_sig (jose_cfg_t * cfg, json_t * jws, json_t * sig, const json_t * jwk)</h3>
<p>Creates one or more signatures in a JWS object. The JWS object (jws<b>) must contain the 'payload' property.</b></p>
<p>All signatures created will be appended to the JWS specified by jws<b>. If the resulting JWS (jws</b>) would contain only a single signature, the JWS will be represented in Flattened JWS JSON Serialization Syntax. Otherwise, it will be represented in General JWS JSON Serialization Syntax.</p>
<p>If jwk<b> contains a JWK, a single signature is created. In this case, jws</b> must contain either a JWS signature object template or NULL. You may specify algorithms or other signature behaviors simply by specifying them in the JOSE headers of the JWS signature object template as defined by RFC 7515. If a required property is missing, sensible defaults will be used and inserted into the JOSE headers; inferring them from the JWK (jwk<b>) where possible.</b></p>
<p>If jwk<b> contains an array of JWKs or a JWKSet, multiple signatures are created. In this case, the sig</b> parameter must contain one of the following values:</p>
<dl> 
<dt>1.</dt> 
<dd>A JWS signature object template that will be used for all signatures. In this case, a copy will be made for each signature and sig<b> will not be modified in any way.</b></dd> 
<dt>2.</dt> 
<dd>An array of JWS signature object templates. Each template will be used with its corresponding JWK from jwk<b>. If the arrays in sig</b> and jwk<b> are a different size, an error will occur.</b></dd> 
<dt>3.</dt> 
<dd>NULL. This has the same effect as passing NULL for each separate key.</dd>
</dl>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jws</i> The JWS object.
<br/>
<i>sig</i> The JWS signature object template(s) or NULL.
<br/>
<i>jwk</i> The JWK(s) or JWKSet used for creating signatures.</p>
<p><b>Returns:</b></p>
<p>On success, true. Otherwise, false.</p> <h3><b>jose_io_t</b>* jose_jws_sig_io (jose_cfg_t * cfg, json_t * jws, json_t * sig, const json_t * jwk)</h3>
<p>Creates one or more signatures in a JWS object using streaming. This function behaves substantially like <b>jose_jws_sig()</b> except:</p>
<p>The payload is not specified in the JWS (jws<b>). Rather, the payload is provided using the returned IO object. The input to the returned IO object will not be internally Base64 encoded. So you may need to prepend the IO chain with the result of </b><b>jose_b64_enc_io()</b><b> (depending on your situation).</b></p>
<p>Likewise, the payload is not stored in the JWS object (jws<b>). This allows for detached payloads and decreases memory use for signatures over large payloads. If you would like to attach the payload, it is your responsibility to do so manually.</b></p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jws</i> The JWS object.
<br/>
<i>sig</i> The JWS signature object template(s) or NULL.
<br/>
<i>jwk</i> The JWK(s) or JWKSet used for creating signatures.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h3>bool jose_jws_ver (jose_cfg_t * cfg, const json_t * jws, const json_t * sig, const json_t * jwk, bool all)</h3>
<p>Verifies signatures of one or more JWKs in a JWS object. The JWS object (jws<b>) must contain the 'payload' property.</b></p>
<p>If a single JWK (jwk<b>) is specified, the all</b> parameter is ignored. In this case, if you would like to verify a particular JWS signature object, you may specify it using the sig<b> parameter. Otherwise, you may simply pass NULL to verify any of the JWS signature objects in the JWS object.</b></p>
<p>If jwk<b> contains an array of JWKs or a JWKSet, the all</b> parameter determines whether a valid signature is required for every JWK in order to successfully validate the JWS. For example, if you set all<b> to false this function will succeed if a valid signature is found for any of the provided JWKs. When using this multiple JWK signature mode, the sig</b> parameter must contain one of the following values:</p>
<dl> 
<dt>1.</dt> 
<dd>A single JWS signature object to validate against all/any of the provided JWKs.</dd> 
<dt>2.</dt> 
<dd>An array of JWS signature objects. In this case, each JWS signature object will be mapped to its corresponding JWK from jwk<b>. If the arrays in sig</b> and jwk<b> are a different size, an error will occur.</b></dd> 
<dt>3.</dt> 
<dd>NULL. This has the same effect as passing NULL for each separate key.</dd>
</dl>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jws</i> The JWS object.
<br/>
<i>sig</i> The JWS signature object(s) to verify or NULL.
<br/>
<i>jwk</i> The JWK(s) or JWKSet used for verifying signatures.
<br/>
<i>all</i> Whether or not to require validation of all JWKs.</p>
<p><b>Returns:</b></p>
<p>On success, true. Otherwise, false.</p> <h3><b>jose_io_t</b>* jose_jws_ver_io (jose_cfg_t * cfg, const json_t * jws, const json_t * sig, const json_t * jwk, bool all)</h3>
<p>Verifies signatures of one or more JWKs in a JWS object using streaming. This function behaves substantially like <b>jose_jws_ver()</b> except:</p>
<p>The payload is not specified in the JWS (jws<b>). Rather, the payload is provided using the returned IO object. The input to the returned IO object will not be internally Base64 encoded. So you may need to prepend the IO chain with the result of </b><b>jose_b64_enc_io()</b><b> (depending on your situation).</b></p>
<p>Final signature verification is delayed until <b>jose_io_t::done()</b> returns.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>jws</i> The JWS object.
<br/>
<i>sig</i> The JWS signature object(s) to verify or NULL.
<br/>
<i>jwk</i> The JWK(s) or JWKSet used for verifying signatures.
<br/>
<i>all</i> Whether or not to require validation of all JWKs.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for José from the source code.</p>
