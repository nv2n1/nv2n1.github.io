---
title: "jwt_builder_error_clear(3)"
name: "jwt_builder_error_clear"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_builder_error_clear/"
description: "jwt_builder_grp – Builder"
---

<p>jwt_builder_grp – Builder</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct jwt_builder jwt_builder_t
Opaque Builder Object.</code></pre><h3>Functions</h3><p>jwt_builder_t * jwt_builder_new (void) Function to create a new builder instance. void jwt_builder_free (jwt_builder_t *builder) Frees a previously created builder object. int jwt_builder_error (const jwt_builder_t *builder) Checks error state of builder object. const char * jwt_builder_error_msg (const jwt_builder_t *builder) Get the error message contained in a builder object. void jwt_builder_error_clear (jwt_builder_t *builder) Clear error state in a builder object. int jwt_builder_setkey (jwt_builder_t *builder, const jwt_alg_t alg, const jwk_item_t *key) Sets a key and algorithm for a builder. int jwt_builder_enable_iat (jwt_builder_t *builder, int enable) Set IssuedAt usage on builder. int jwt_builder_setcb (jwt_builder_t *builder, jwt_callback_t cb, void *ctx) Set a callback for generating tokens. void * jwt_builder_getctx (jwt_builder_t *builder) Retrieve the callback context that was previously set. char * jwt_builder_generate (jwt_builder_t *builder) Generate a token.</p><h2>Detailed Description</h2>
<p>Creating a JWT token involves several steps. First is creating a <b>jwt_builder_t</b> object, which can be thought of as a JWT factory. Once configured, you can use it to create tokens with pre-defined claims.</p> <h2>Typedef Documentation</h2> <h3>typedef struct jwt_builder <b>jwt_builder_t</b></h3>
<p>Opaque Builder Object.</p> <h2>Function Documentation</h2> <h3>int jwt_builder_enable_iat (<b>jwt_builder_t</b> * builder, int enable)</h3>
<p>Set IssuedAt usage on builder. By default, the builder will set the iat claim to all tokens. You can enable or disable this using this function.</p>

<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>enable</i> 0 to disable, any other value to enable</p>
<p><b>Returns</b></p>
<p>Previous value (0 or 1), or -1 on error</p> <h3>int jwt_builder_error (const <b>jwt_builder_t</b> * builder)</h3>
<p>Checks error state of builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object</p>
<p><b>Returns</b></p>
<p>0 if no errors exist, non-zero otherwise</p> <h3>void jwt_builder_error_clear (<b>jwt_builder_t</b> * builder)</h3>
<p>Clear error state in a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object</p> <h3>const char * jwt_builder_error_msg (const <b>jwt_builder_t</b> * builder)</h3>
<p>Get the error message contained in a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object</p>
<p><b>Returns</b></p>
<p>Pointer to a string with the error message. Can be an empty string if there is no error. Never returns NULL.</p> <h3>void jwt_builder_free (<b>jwt_builder_t</b> * builder)</h3>
<p>Frees a previously created builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object</p> <h3>char * jwt_builder_generate (<b>jwt_builder_t</b> * builder)</h3>
<p>Generate a token. The result of this function is to generate a string containing a JWT. A token is represetned by 3 parts: header.payload.sig. Each part is Base64url Encoded. An example would be:</p>

<pre>eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3MzY0MzI0MzR9.iDn6N9JsAdUPF11ow0skIfc9eJc2wGRIq30RSRZ8_68</pre>
<p>When decoded, the header and payload would look like this (excluding the signature block)::</p>

<pre>{&quot;alg&quot;:&quot;HS256&quot;,&quot;typ&quot;:&quot;JWT&quot;}.{&quot;iat&quot;:1736432434}</pre>
<p>If pretty printed:</p>

<pre>{
   &quot;alg&quot;: &quot;HS256&quot;,
   &quot;typ&quot;: &quot;JWT&quot;
}
.
{
   &quot;iat&quot;: 1736432434
}</pre>
<p>The signature block is a cryptographic hash. Its length and format is dependent on the algorithm being used.</p>

<p>A simple usage with no signature or payload would be:</p>

<pre>jwt_builder_t *builder = NULL;
builder = jwt_builder_new();
if (builder) {
    char *out = jwt_builder_generate(builder);
    if (out) {
        printf(&quot;%s\n&quot;, out);
        free(out);
    }
}
jwt_builder_free(builder);</pre>
<p><b>Note</b></p>
<p>If you set a callback for this builder, this is when it will be called.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object</p>
<p><b>Returns</b></p>
<p>A string containing a JWT. Caller is respondible for freeing the memory for this string. On error, NULL is returned and error is set in the builder object.</p> <h3>void * jwt_builder_getctx (<b>jwt_builder_t</b> * builder)</h3>
<p>Retrieve the callback context that was previously set. This is useful for accessing the context that was previously passed in the setcb function.</p>

<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object</p>
<p><b>Returns</b></p>
<p>Pointer to the context or NULL</p> <h3><b>jwt_builder_t</b> * jwt_builder_new (void )</h3>
<p>Function to create a new builder instance.</p>
<p><b>Returns</b></p>
<p>Pointer to a builder object on success, NULL on failure</p> <h3>int jwt_builder_setcb (<b>jwt_builder_t</b> * builder, <b>jwt_callback_t</b> cb, void * ctx)</h3>
<p>Set a callback for generating tokens. When generating a token, this callback will be run after <b>jwt_t</b> has been created, but before the token is encoded. During this, the callback can set, change, or remove claims and header attributes. It can also use the <b>jwt_value_t</b> structure to set a key and alg to use when signing the token.</p>

<p>The ctx value is also passed to the callback as part of the <b>jwt_value_t</b> struct.</p>

<p><b>Note</b></p>
<p>Calling this with a NULL cb param and a new ctx param after already setting the callback will allow updating the ctx passed to the callback. Calling with both values as NULL will disable the callback completely.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>cb</i> Pointer to a callback function
<br/>
<i>ctx</i> Pointer to data to pass to the callback function</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero otherwise with error set in the builder</p> <h3>int jwt_builder_setkey (<b>jwt_builder_t</b> * builder, const <b>jwt_alg_t</b> alg, const <b>jwk_item_t</b> * key)</h3>
<p>Sets a key and algorithm for a builder. The values here must make sense. This table shows what will or won't pass as far as algorithm matching between the alg param and the alg in <b>jwk_item_t</b>. Where alg-A means one specific algorithm (not none) and alg-B represents another (also not none). The none is used to represent no algorithm being set. NULL represents that <b>jwk_item_t</b> pointer is NULL.</p>

<p>alg jwt_item_t Result alg-A alg-A :white_check_mark: none alg-A :white_check_mark: alg-A none :white_check_mark: none NULL :warning: alg-A alg-B :x: alg-A NULL :x:</p>

<p><b>Warning</b></p>
<p>The warning represents an insecure token. Using insecure tokens is not very useful and strongly discouraged.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>alg</i> A valid <b>jwt_alg_t</b> type
<br/>
<i>key</i> A JWK key object</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero otherwise with error set in the builder</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
