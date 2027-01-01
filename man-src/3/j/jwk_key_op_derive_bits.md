---
title: "JWK_KEY_OP_DERIVE_BITS(3)"
name: "jwk_key_op_derive_bits"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwk_key_op_derive_bits/"
description: "jwks_item_grp – JSON Web Key Usage"
---

<p>jwks_item_grp – JSON Web Key Usage</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct jwk_item jwk_item_t
Object representation of a JWK.</code></pre><h3>Enumerations</h3><p>enum jwk_key_type_t { JWK_KEY_TYPE_NONE = 0, JWK_KEY_TYPE_EC, JWK_KEY_TYPE_RSA, JWK_KEY_TYPE_OKP, JWK_KEY_TYPE_OCT } JWK Key Types. enum jwk_pub_key_use_t { JWK_PUB_KEY_USE_NONE = 0, JWK_PUB_KEY_USE_SIG, JWK_PUB_KEY_USE_ENC } Usage types for JWK public keys. enum jwk_key_op_t { JWK_KEY_OP_NONE = 0x0000, JWK_KEY_OP_SIGN = 0x0001, JWK_KEY_OP_VERIFY = 0x0002, JWK_KEY_OP_ENCRYPT = 0x0004, JWK_KEY_OP_DECRYPT = 0x0008, JWK_KEY_OP_WRAP = 0x0010, JWK_KEY_OP_UNWRAP = 0x0020, JWK_KEY_OP_DERIVE_KEY = 0x0040, JWK_KEY_OP_DERIVE_BITS = 0x0080, JWK_KEY_OP_INVALID = 0xffff } Allowed key operations for JWK private keys.</p><h3>Functions</h3><p>const jwk_item_t * jwks_item_get (const jwk_set_t *jwk_set, size_t index) Return the index'th jwk_item in the jwk_set. jwk_item_t * jwks_find_bykid (jwk_set_t *jwk_set, const char *kid) Find a jwk_item_t with a specific kid (Key ID). int jwks_item_is_private (const jwk_item_t *item) Whether this key is private (or public). int jwks_item_error (const jwk_item_t *item) Check the error condition for this JWK. const char * jwks_item_error_msg (const jwk_item_t *item) Check the error message for a JWK Item. const char * jwks_item_curve (const jwk_item_t *item) A curve name, if applicable, for this key. const char * jwks_item_kid (const jwk_item_t *item) A kid (Key ID) for this JWK. jwt_alg_t jwks_item_alg (const jwk_item_t *item) The algorithm for this JWK. jwk_key_type_t jwks_item_kty (const jwk_item_t *item) The Key Type of this JWK. jwk_pub_key_use_t jwks_item_use (const jwk_item_t *item) The use"fieldforthisJWK. jwk_key_op_t jwks_item_key_ops (const jwk_item_t *item) The key_ops"fieldforthisJWK. const char * jwks_item_pem (const jwk_item_t *item) The PEM generated for the JWK. int jwks_item_key_oct (const jwk_item_t *item, const unsigned char **buf, size_t *len) Retrieve binary octet data of a key. int jwks_item_key_bits (const jwk_item_t *item) The number of bits in this JWK. int jwks_item_free (jwk_set_t *jwk_set, size_t index) Free remove and free the nth jwk_item_t in a jwk_set. int jwks_item_free_all (jwk_set_t *jwk_set) Remove and free all jwk_item_t in a jwk_set_t. int jwks_item_free_bad (jwk_set_t *jwk_set) Free all keys marked with an error in a jwk_set_t. size_t jwks_item_count (const jwk_set_t *jwk_set) Return the number of keys in a jwk_set_t.</p><h2>Detailed Description</h2>
<p>Functionality for using a JWK (represented as a <b>jwk_item_t</b>) to sign and validate JWT objects.</p> <h2>Typedef Documentation</h2> <h3>typedef struct jwk_item <b>jwk_item_t</b></h3>
<p>Object representation of a JWK. This object is produced by importing a JWK or JWKS into a <b>jwk_set_t</b> object. It represents single key and is used when generating or verifying JWT.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>jwk_key_op_t</b></h3>
<p>Allowed key operations for JWK private keys. Corresponds to the &quot;key_ops&quot; attribute in a JWK that represents a private key. These can be bitwise compares to the key_ops attribute of a <b>jwk_item_t</b>. These flags are used internally to decide if a JWK can be used for certain operations.</p>

<pre>if (jwk_item_t.key_ops &amp; (JWK_KEY_OP_SIGN | JWK_KEY_OP_ENCRYPT)) {
    ...
}</pre>
<p>RFC-7517 Sec 4.3</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWK_KEY_OP_NONE </i></b></dt> 
<dd>No key_op set</dd> 
<dt><b><i>JWK_KEY_OP_SIGN </i></b></dt> 
<dd>Signing</dd> 
<dt><b><i>JWK_KEY_OP_VERIFY </i></b></dt> 
<dd>Signature verification</dd> 
<dt><b><i>JWK_KEY_OP_ENCRYPT </i></b></dt> 
<dd>Used for encryption</dd> 
<dt><b><i>JWK_KEY_OP_DECRYPT </i></b></dt> 
<dd>Used for decrypting</dd> 
<dt><b><i>JWK_KEY_OP_WRAP </i></b></dt> 
<dd>For wrapping other keys</dd> 
<dt><b><i>JWK_KEY_OP_UNWRAP </i></b></dt> 
<dd>For unwrappng other keys</dd> 
<dt><b><i>JWK_KEY_OP_DERIVE_KEY </i></b></dt> 
<dd>Key derivation</dd> 
<dt><b><i>JWK_KEY_OP_DERIVE_BITS </i></b></dt> 
<dd>Bits derivation</dd> 
<dt><b><i>JWK_KEY_OP_INVALID </i></b></dt> 
<dd>Invalid key_ops in JWK</dd>
</dl> <h3>enum <b>jwk_key_type_t</b></h3>
<p>JWK Key Types. Corresponds to the &quot;kty&quot; attribute of the JWK.</p>

<p>RFC-7517 Sec 4.1 RFC-7518 Sec 6.1</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWK_KEY_TYPE_NONE </i></b></dt> 
<dd>Unused on valid keys</dd> 
<dt><b><i>JWK_KEY_TYPE_EC </i></b></dt> 
<dd>Elliptic Curve keys</dd> 
<dt><b><i>JWK_KEY_TYPE_RSA </i></b></dt> 
<dd>RSA keys (RSA and RSA-PSS)</dd> 
<dt><b><i>JWK_KEY_TYPE_OKP </i></b></dt> 
<dd>Octet Key Pair (e.g. EdDSA)</dd> 
<dt><b><i>JWK_KEY_TYPE_OCT </i></b></dt> 
<dd>Octet sequence (e.g. HS256)</dd>
</dl> <h3>enum <b>jwk_pub_key_use_t</b></h3>
<p>Usage types for JWK public keys. Corresponds to the &quot;use&quot; attribute in a JWK the represents a public key.</p>

<p>RFC-7517 Sec 4.2</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWK_PUB_KEY_USE_NONE </i></b></dt> 
<dd>No usable attribute was set</dd> 
<dt><b><i>JWK_PUB_KEY_USE_SIG </i></b></dt> 
<dd>Signature key (JWS)</dd> 
<dt><b><i>JWK_PUB_KEY_USE_ENC </i></b></dt> 
<dd>Encryption key (JWE)</dd>
</dl> <h2>Function Documentation</h2> <h3><b>jwk_item_t</b> * jwks_find_bykid (<b>jwk_set_t</b> * jwk_set, const char * kid)</h3>
<p>Find a <b>jwk_item_t</b> with a specific kid (Key ID). LibJWT does not ensure that kid's are unique in a given keyring, so care must be taken. This will return the first match.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b>
<br/>
<i>kid</i> String representing a kid to find</p>
<p><b>Returns</b></p>
<p>A <b>jwk_item_t</b> object or NULL if none found</p> <h3><b>jwt_alg_t</b> jwks_item_alg (const <b>jwk_item_t</b> * item)</h3>
<p>The algorithm for this JWK. It is perfectly valid for this to be JWT_ALG_NONE.</p>

<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A <b>jwt_alg_t</b> type of this key</p> <h3>size_t jwks_item_count (const <b>jwk_set_t</b> * jwk_set)</h3>
<p>Return the number of keys in a <b>jwk_set_t</b>.</p>
<p><b>Parameters</b></p>
<p><i>jwk_set</i> Pointer to a JWKS object</p>
<p><b>Returns</b></p>
<p>The number of items in the set</p> <h3>const char * jwks_item_curve (const <b>jwk_item_t</b> * item)</h3>
<p>A curve name, if applicable, for this key. Mainly applies to EC and OKP (EdDSA) type keys.</p>

<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A string of the curve name if one exists. NULL otherwise.</p> <h3>int jwks_item_error (const <b>jwk_item_t</b> * item)</h3>
<p>Check the error condition for this JWK.</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>1 for true, 0 for false</p> <h3>const char * jwks_item_error_msg (const <b>jwk_item_t</b> * item)</h3>
<p>Check the error message for a JWK Item.</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A string message. Empty string if no error.</p> <h3>int jwks_item_free (<b>jwk_set_t</b> * jwk_set, size_t index)</h3>
<p>Free remove and free the nth <b>jwk_item_t</b> in a jwk_set.</p>
<p><b>Parameters</b></p>
<p><i>jwk_set</i> Pointer to a JWKS object
<br/>
<i>index</i> the position of the item in the index</p>
<p><b>Returns</b></p>
<p>0 if no item was was deleted (found), 1 if it was</p> <h3>int jwks_item_free_all (<b>jwk_set_t</b> * jwk_set)</h3>
<p>Remove and free all <b>jwk_item_t</b> in a <b>jwk_set_t</b>. The <b>jwk_set_t</b> becomes an empty set.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> Pointer to a JWKS object</p>
<p><b>Returns</b></p>
<p>The number of items deleted</p> <h3>int jwks_item_free_bad (<b>jwk_set_t</b> * jwk_set)</h3>
<p>Free all keys marked with an error in a <b>jwk_set_t</b>. The <b>jwk_set_t</b> becomes an empty set.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> Pointer to a JWKS object</p>
<p><b>Returns</b></p>
<p>The number of items with an error that were deleted</p> <h3>const <b>jwk_item_t</b> * jwks_item_get (const <b>jwk_set_t</b> * jwk_set, size_t index)</h3>
<p>Return the index'th jwk_item in the jwk_set. Allows you to obtain the raw jwk_item. NOTE, this is not a copy of the item, which means if the jwk_set is freed, then this data is freed and cannot be used.</p>

<p><b>Parameters</b></p>
<p><i>jwk_set</i> An existing <b>jwk_set_t</b>
<br/>
<i>index</i> Index of the jwk_set</p>
<p><b>Returns</b></p>
<p>A valid <b>jwk_item_t</b> or NULL if it doesn't exist</p>
<p><b>Warning</b></p>
<p>The index of an item in a keyring can change if items are deleted. Effort is made to add new JWK to the end of the set, so this should not affect the index of previous items.</p> <h3>int jwks_item_is_private (const <b>jwk_item_t</b> * item)</h3>
<p>Whether this key is private (or public).</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>1 for true, 0 for false</p> <h3>int jwks_item_key_bits (const <b>jwk_item_t</b> * item)</h3>
<p>The number of bits in this JWK. This is relevant to the key type (kty). E.g. an RSA key would have at least 2048 bits, and an EC key would be 256, 384, or 521 bits, etc.</p>

<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>The number of bits for the key</p> <h3>int jwks_item_key_oct (const <b>jwk_item_t</b> * item, const unsigned char ** buf, size_t * len)</h3>
<p>Retrieve binary octet data of a key. Only valid for JWT_KEY_TYPE_OCT.</p>

<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item
<br/>
<i>buf</i> Pointer to a pointer buffer
<br/>
<i>len</i> Pointer to a length</p>
<p><b>Returns</b></p>
<p>0 on success. buf will point to data of len length. Non-zero on error.</p> <h3><b>jwk_key_op_t</b> jwks_item_key_ops (const <b>jwk_item_t</b> * item)</h3>
<p>The &quot;key_ops&quot; field for this JWK.</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A <b>jwk_key_op_t</b> type for this key which represents all of the &quot;key_ops&quot; supported as a bit field.</p> <h3>const char * jwks_item_kid (const <b>jwk_item_t</b> * item)</h3>
<p>A kid (Key ID) for this JWK.</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A string of the kid if one exists. NULL otherwise.</p> <h3><b>jwk_key_type_t</b> jwks_item_kty (const <b>jwk_item_t</b> * item)</h3>
<p>The Key Type of this JWK.</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A <b>jwk_key_type_t</b> type for this key</p> <h3>const char * jwks_item_pem (const <b>jwk_item_t</b> * item)</h3>
<p>The PEM generated for the JWK. This is an optional field that may or may not be supported depending on which crypto backend is in use. It is provided as a courtesy.</p>

<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A string of the PEM file for this key or NULL if none exists</p> <h3><b>jwk_pub_key_use_t</b> jwks_item_use (const <b>jwk_item_t</b> * item)</h3>
<p>The &quot;use&quot; field for this JWK.</p>
<p><b>Parameters</b></p>
<p><i>item</i> A JWK Item</p>
<p><b>Returns</b></p>
<p>A <b>jwk_pub_key_use_t</b> type for this key</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
