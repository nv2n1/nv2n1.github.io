---
title: "jwks_create_fromfile(3)"
name: "jwks_create_fromfile"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwks_create_fromfile/"
description: "jwks_core_grp – JWK Management"
---

<p>jwks_core_grp – JWK Management</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct jwk_set jwk_set_t
Opaque JWKS object.</code></pre><h3>Functions</h3><pre><code>jwk_set_t * jwks_load (jwk_set_t *jwk_set, const char *jwk_json_str)
Create or add to a keyring from a null terminated string. jwk_set_t * jwks_load_strn (jwk_set_t *jwk_set, const char *jwk_json_str, const size_t len)
Create or add to a keyring from a string of known length. jwk_set_t * jwks_load_fromfile (jwk_set_t *jwk_set, const char *file_name)
Create or add to a keyring from a file. jwk_set_t * jwks_load_fromfp (jwk_set_t *jwk_set, FILE *input)
Create or add to a keyring from a FILE pointer. jwk_set_t * jwks_load_fromurl (jwk_set_t *jwk_set, const char *url, int verify)
Create or add to a keyring from a URL. jwk_set_t * jwks_create (const char *jwk_json_str)
Wrapper around jwks_load() that explicitly creates a new keyring. jwk_set_t * jwks_create_strn (const char *jwk_json_str, const size_t len)
Wrapper around jwks_load_strn() that explicitly creates a new keyring. jwk_set_t * jwks_create_fromfile (const char *file_name)
Wrapper around jwks_load_fromfile() that explicitly creates a new keyring. jwk_set_t * jwks_create_fromfp (FILE *input)
Wrapper around jwks_load_fromfp() that explicitly creates a new keyring. jwk_set_t * jwks_create_fromurl (const char *url, int verify)
Wrapper around jwks_load_fromurl() that explicitly creates a new keyring. int jwks_error (const jwk_set_t *jwk_set)
Check if there is an error with a jwk_set. int jwks_error_any (const jwk_set_t *jwk_set)
Check if there is an error within the jwk_set and any of the jwk_item_t in the set. const char * jwks_error_msg (const jwk_set_t *jwk_set)
Retrieve an error message from a jwk_set. void jwks_error_clear (jwk_set_t *jwk_set)
Clear an error condition in a jwk_set. void jwks_free (jwk_set_t *jwk_set)</code></pre><h2>Detailed Description</h2>
<p>Functions to handle JSON that represents JWK and JWKS for use in validating or signing JWT objects.</p>

<p><b>Note</b></p>
<p>The jwks_create functions are convenience wrappers around the same-named jwks_load functions. They explicitly create a keyring.</p>
<p>If you want to create an empty keyring, simply call jwks_create(NULL)</p> <h2>Typedef Documentation</h2> <h3>typedef struct jwk_set <b>jwk_set_t</b></h3>
<p>Opaque JWKS object. Used for working with JSON Web Keys and JWK Sets (JWKS).</p>

<p><b>Remarks</b></p>
<p>All JWK operations require that you import your JWK into a <b>jwk_set_t</b> first. Internal, LibJWT creates a <b>jwk_set_t</b> even for single keys. This makes code pretty much the same whether working with one JWK or a set of them.</p> <h2>Function Documentation</h2> <h3><b>jwk_set_t</b> * jwks_create (const char * jwk_json_str)</h3>
<p>Wrapper around <b>jwks_load()</b> that explicitly creates a new keyring.</p> <h3><b>jwk_set_t</b> * jwks_create_fromfile (const char * file_name)</h3>
<p>Wrapper around <b>jwks_load_fromfile()</b> that explicitly creates a new keyring.</p> <h3><b>jwk_set_t</b> * jwks_create_fromfp (FILE * input)</h3>
<p>Wrapper around <b>jwks_load_fromfp()</b> that explicitly creates a new keyring.</p> <h3><b>jwk_set_t</b> * jwks_create_fromurl (const char * url, int verify)</h3>
<p>Wrapper around <b>jwks_load_fromurl()</b> that explicitly creates a new keyring.</p> <h3><b>jwk_set_t</b> * jwks_create_strn (const char * jwk_json_str, const size_t len)</h3>
<p>Wrapper around <b>jwks_load_strn()</b> that explicitly creates a new keyring.</p> <h3>int jwks_error (const <b>jwk_set_t</b> * jwk_set)</h3>
<p>Check if there is an error with a jwk_set. An Error in a jwk_set is usually passive and generally means there was an issue loading the JWK(S) data.</p>

<p>To get a string describing the error, use <b>jwks_error_msg()</b>. You can clear the error with <b>jwks_error_clear()</b>.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b></p>
<p><b>Returns</b></p>
<p>0 if no error exists, 1 if it does exists.</p> <h3>int jwks_error_any (const <b>jwk_set_t</b> * jwk_set)</h3>
<p>Check if there is an error within the jwk_set and any of the <b>jwk_item_t</b> in the set.</p>
<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b></p>
<p><b>Returns</b></p>
<p>0 if no error exists, or the number of errors in the set</p> <h3>void jwks_error_clear (<b>jwk_set_t</b> * jwk_set)</h3>
<p>Clear an error condition in a jwk_set.</p>
<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b></p> <h3>const char * jwks_error_msg (const <b>jwk_set_t</b> * jwk_set)</h3>
<p>Retrieve an error message from a jwk_set.</p>
<p><b>Note</b></p>
<p>A zero length string is valid even if <b>jwks_error()</b> returns non-zero.</p>
<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b></p>
<p><b>Returns</b></p>
<p>A string message. The string may be empty.</p> <h3>void jwks_free (<b>jwk_set_t</b> * jwk_set)</h3>
<p>Free all memory associated with a jwt_set_t, including any <b>jwk_item_t</b> in the set.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b></p> <h3><b>jwk_set_t</b> * jwks_load (<b>jwk_set_t</b> * jwk_set, const char * jwk_json_str)</h3>
<p>Create or add to a keyring from a null terminated string. This function, and the utility versions, allow you to create a keyring used to verify and/or create JSON Web Tokens. It accepts either single JWK or a JWKS (JSON Web Token Set).</p>

<p>If you want to create a new set, then pass NULL as the first argument. If you want to add to an existing keyring, then pass that as the first argument.</p>

<p>If non-NULL is returned, you should then check to make sure there is no error with <b>jwks_error()</b>. There may be errors on individual JWK items in the set. You can check if there are any with <b>jwks_error_any()</b>.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> Either NULL to create a new set, or an existing jwt_set to add new keys to it.
<br/>
<i>jwk_json_str</i> JSON string representation of a single key or array of &quot;keys&quot;.</p>
<p><b>Returns</b></p>
<p>A valid jwt_set_t on success. On failure, either NULL or a jwt_set_t with error set. NULL generally means ENOMEM.</p> <h3><b>jwk_set_t</b> * jwks_load_fromfile (<b>jwk_set_t</b> * jwk_set, const char * file_name)</h3>
<p>Create or add to a keyring from a file. The JSON will be read from a file on the system. Must be readable by the running process. The end result of this function is the same as jwks_load.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> Either NULL to create a new set, or an existing jwt_set to add new keys to it.
<br/>
<i>file_name</i> A file containing a JSON representation of a single key or array of &quot;keys&quot;.</p>
<p><b>Returns</b></p>
<p>A valid jwt_set_t on success. On failure, either NULL or a jwt_set_t with error set. NULL generally means ENOMEM.</p> <h3><b>jwk_set_t</b> * jwks_load_fromfp (<b>jwk_set_t</b> * jwk_set, FILE * input)</h3>
<p>Create or add to a keyring from a FILE pointer. The JSON will be read from a FILE pointer. The end result of this function is the same as jwks_load. The FILE pointer must be set to the starting position of the JWK data. This function will read until it reaches EOF or invalid JSON data.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> Either NULL to create a new set, or an existing jwt_set to add new keys to it.
<br/>
<i>input</i> A FILE pointer where the JSON representation of a single key or array of &quot;keys&quot; can be fread() from.</p>
<p><b>Returns</b></p>
<p>A valid jwt_set_t on success. On failure, either NULL or a jwt_set_t with error set. NULL generally means ENOMEM.</p> <h3><b>jwk_set_t</b> * jwks_load_fromurl (<b>jwk_set_t</b> * jwk_set, const char * url, int verify)</h3>
<p>Create or add to a keyring from a URL. The JSON will be retrieved from a URL. This can be any URL understood by by Libcurl.</p>

<p>Example: https://example.com/.well-known/jwks.json</p>

<p><b>Warning</b></p>
<p>You should not have private keys available on public web sites.</p>
<p><b>Parameters</b></p>
<p><i>jwk_set</i> Either NULL to create a new set, or an existing jwt_set to add new keys to it.
<br/>
<i>url</i> A string URL to where the JSON representation of a single key or array of &quot;keys&quot; can be retrieved from. Generally a json file.
<br/>
<i>verify</i> Set to 1 to verify the Host, 2 to verify Host and Peer. 2 is recommended unless you really need to disable with 0.</p>
<p><b>Returns</b></p>
<p>A valid jwt_set_t on success. On failure, either NULL or a jwt_set_t with error set. NULL generally means ENOMEM.</p> <h3><b>jwk_set_t</b> * jwks_load_strn (<b>jwk_set_t</b> * jwk_set, const char * jwk_json_str, const size_t len)</h3>
<p>Create or add to a keyring from a string of known length. Useful if the string is not null terminated. Otherwise, it works the same as <b>jwks_load()</b>.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> Either NULL to create a new set, or an existing jwt_set to add new keys to it.
<br/>
<i>jwk_json_str</i> JSON string representation of a single key or array of &quot;keys&quot;.
<br/>
<i>len</i> The length of jwk_json_str that represents the key(s) being read.</p>
<p><b>Returns</b></p>
<p>A valid jwt_set_t on success. On failure, either NULL or a jwt_set_t with error set. NULL generally means ENOMEM.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
