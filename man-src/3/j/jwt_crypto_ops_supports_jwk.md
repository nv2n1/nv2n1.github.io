---
title: "jwt_crypto_ops_supports_jwk(3)"
name: "jwt_crypto_ops_supports_jwk"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_crypto_ops_supports_jwk/"
description: "jwt_crypto_grp – Cryptographic Ops"
---

<p>jwt_crypto_grp – Cryptographic Ops</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum jwt_crypto_provider_t { JWT_CRYPTO_OPS_NONE = 0, JWT_CRYPTO_OPS_OPENSSL, JWT_CRYPTO_OPS_GNUTLS, JWT_CRYPTO_OPS_MBEDTLS, JWT_CRYPTO_OPS_ANY } Different providers for crypto operations.</p><h3>Functions</h3><pre><code>const char * jwt_get_crypto_ops (void)
jwt_crypto_provider_t jwt_get_crypto_ops_t (void)
int jwt_set_crypto_ops (const char *opname)
int jwt_set_crypto_ops_t (jwt_crypto_provider_t opname)
int jwt_crypto_ops_supports_jwk (void)</code></pre><h2>Detailed Description</h2>
<p>Functions used to set and get which crypto operations are used</p>

<p>LibJWT supports several crypto libraries, mainly &quot;openssl&quot;, &quot;gnutls&quot;, and &quot;mbedtls&quot;. By default, &quot;openssl&quot; is used.</p>

<p><b>Warning</b></p>
<p>Changing the crypto operations is not thread safe. You must protect changing them with some sort of lock, including locking around usage of the operations themselves. Ideally, you should only perform this at the start of your application before using any of LibJWTs functions. Failing to follow this guide can lead to crashes in certain situations.</p>
<p><b>Remarks</b></p>
<p>ENVIRONMENT: You can set JWT_CRYPTO to the default operations you wish to use. If JWT_CRYPTO is invalid, an error message will be printed to the console when LibJWT is loaded by the application.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>jwt_crypto_provider_t</b></h3>
<p>Different providers for crypto operations. Used to set or test the underlying cryptographic library provider.</p>

<p><b>Remarks</b></p>
<p>These being present are not a guarantee that the JWT library has been compiled to support it. Also, certain functions of the library may not be supported by each. For example, not all of them support JWKS operations.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWT_CRYPTO_OPS_NONE </i></b></dt> 
<dd>Used for error handling</dd> 
<dt><b><i>JWT_CRYPTO_OPS_OPENSSL </i></b></dt> 
<dd>OpenSSL Library</dd> 
<dt><b><i>JWT_CRYPTO_OPS_GNUTLS </i></b></dt> 
<dd>GnuTLS Library</dd> 
<dt><b><i>JWT_CRYPTO_OPS_MBEDTLS </i></b></dt> 
<dd>MBedTLS embedded library</dd> 
<dt><b><i>JWT_CRYPTO_OPS_ANY </i></b></dt> 
<dd>Used internally for hmac keys</dd>
</dl> <h2>Function Documentation</h2> <h3>int jwt_crypto_ops_supports_jwk (void )</h3>
<p>Check if the current crypto operations support JWK usage</p>

<p><b>Returns</b></p>
<p>1 if it does, 0 if not</p> <h3>const char * jwt_get_crypto_ops (void )</h3>
<p>Retrieve the name of the current crypto operations being used.</p>

<p><b>Returns</b></p>
<p>name of the crypto operation set</p> <h3><b>jwt_crypto_provider_t</b> jwt_get_crypto_ops_t (void )</h3>
<p>Retrieve the type of the current crypto operations being used.</p>

<p><b>Returns</b></p>
<p><b>jwt_crypto_provider_t</b> of the crypto operation set</p> <h3>int jwt_set_crypto_ops (const char * opname)</h3>
<p>Set the crypto operations to the named set.</p>

<p>The opname is one of the available operators in the compiled version of LibJWT. Most times, this is either &quot;openssl&quot; or &quot;gnutls&quot;.</p>

<p><b>Parameters</b></p>
<p><i>opname</i> the name of the crypto operation to set</p>
<p><b>Returns</b></p>
<p>0 on success, 1 for error</p> <h3>int jwt_set_crypto_ops_t (<b>jwt_crypto_provider_t</b> opname)</h3>
<p>Set the crypto operations to a <b>jwt_crypto_provider_t</b> type</p>

<p>The same as <b>jwt_set_crypto_ops()</b>, but uses the type as opname</p>

<p><b>Parameters</b></p>
<p><i>opname</i> A valid <b>jwt_crypto_provider_t</b> type</p>
<p><b>Returns</b></p>
<p>0 on success, 1 for error</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
