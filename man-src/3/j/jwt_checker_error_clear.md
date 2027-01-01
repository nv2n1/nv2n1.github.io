---
title: "jwt_checker_error_clear(3)"
name: "jwt_checker_error_clear"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_checker_error_clear/"
description: "jwt_checker_grp – Checker"
---

<p>jwt_checker_grp – Checker</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct jwt_checker jwt_checker_t
Opaque Checker object.</code></pre><h3>Functions</h3><p>jwt_checker_t * jwt_checker_new (void) Function to create a new checker instance. void jwt_checker_free (jwt_checker_t *checker) Frees a previously created checker object. int jwt_checker_error (const jwt_checker_t *checker) Checks error state of checker object. const char * jwt_checker_error_msg (const jwt_checker_t *checker) Get the error message contained in a checker object. void jwt_checker_error_clear (jwt_checker_t *checker) Clear error state in a checker object. int jwt_checker_setkey (jwt_checker_t *checker, const jwt_alg_t alg, const jwk_item_t *key) Sets a key and algorithm for a checker. int jwt_checker_setcb (jwt_checker_t *checker, jwt_callback_t cb, void *ctx) Set a callback for generating tokens. void * jwt_checker_getctx (jwt_checker_t *checker) Retrieve the callback context that was previously set. int jwt_checker_verify (jwt_checker_t *checker, const char *token) Verify a token.</p><h2>Detailed Description</h2>
<p>Validating a JWT involves decoding the Base64url parts of the JWT then verifying claims and the signature hash. The checker object allows you to configure how you want to perform these steps so you can easily process tokens with one simple call.</p> <h2>Typedef Documentation</h2> <h3>typedef struct jwt_checker <b>jwt_checker_t</b></h3>
<p>Opaque Checker object.</p> <h2>Function Documentation</h2> <h3>int jwt_checker_error (const <b>jwt_checker_t</b> * checker)</h3>
<p>Checks error state of checker object.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object</p>
<p><b>Returns</b></p>
<p>0 if no errors exist, non-zero otherwise</p> <h3>void jwt_checker_error_clear (<b>jwt_checker_t</b> * checker)</h3>
<p>Clear error state in a checker object.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object</p> <h3>const char * jwt_checker_error_msg (const <b>jwt_checker_t</b> * checker)</h3>
<p>Get the error message contained in a checker object.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object</p>
<p><b>Returns</b></p>
<p>Pointer to a string with the error message. Can be an empty string if there is no error. Never returns NULL.</p> <h3>void jwt_checker_free (<b>jwt_checker_t</b> * checker)</h3>
<p>Frees a previously created checker object.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object</p> <h3>void * jwt_checker_getctx (<b>jwt_checker_t</b> * checker)</h3>
<p>Retrieve the callback context that was previously set. This is useful for accessing the context that was previously passed in the setcb function.</p>

<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object</p>
<p><b>Returns</b></p>
<p>Pointer to the context or NULL</p> <h3><b>jwt_checker_t</b> * jwt_checker_new (void )</h3>
<p>Function to create a new checker instance.</p>
<p><b>Returns</b></p>
<p>Pointer to a checker object on success, NULL on failure</p> <h3>int jwt_checker_setcb (<b>jwt_checker_t</b> * checker, <b>jwt_callback_t</b> cb, void * ctx)</h3>
<p>Set a callback for generating tokens. When verifying a token, this callback will be run after <b>jwt_t</b> has been parsed, but before the token is verified (including signature verification). During this, the callback should only inspect the header or claims in the JWT. Any attempts to make changes to the <b>jwt_t</b> object will not change the rest of the process.</p>

<p>The callback can also set the key and algorithm used to verify the signature. If the callback returns non-zero, then processing will stop and return an error.</p>

<p>The ctx value is also passed to the callback as part of the <b>jwt_value_t</b> struct.</p>

<p><b>Note</b></p>
<p>Calling this with a NULL cb param and a new ctx param after already setting the callback will allow updating the ctx passed to the callback. Calling with both values as NULL will disable the callback completely.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>cb</i> Pointer to a callback function
<br/>
<i>ctx</i> Pointer to data to pass to the callback function</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero otherwise with error set in the checker</p> <h3>int jwt_checker_setkey (<b>jwt_checker_t</b> * checker, const <b>jwt_alg_t</b> alg, const <b>jwk_item_t</b> * key)</h3>
<p>Sets a key and algorithm for a checker. See <b>jwt_builder_setkey</b> for detailed information.</p>

<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>alg</i> A valid <b>jwt_alg_t</b> type
<br/>
<i>key</i> A JWK key object</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero otherwise with error set in the checker</p> <h3>int jwt_checker_verify (<b>jwt_checker_t</b> * checker, const char * token)</h3>
<p>Verify a token.</p>
<p><b>Note</b></p>
<p>If you set a callback for this checker, this is when it will be called.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>token</i> A string containing a token to be verified</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero otherwise with error set in the checker</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
