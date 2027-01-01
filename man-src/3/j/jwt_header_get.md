---
title: "jwt_header_get(3)"
name: "jwt_header_get"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_header_get/"
description: "jwt_object_grp – JWT Functions"
---

<p>jwt_object_grp – JWT Functions</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct jwt_config_t Structure used to pass state with a user callback.</p><h3>Typedefs</h3><pre><code>typedef struct jwt jwt_t
Opaque JWT object. typedef int(* jwt_callback_t) (jwt_t *, jwt_config_t *)
General callback for generation and verification of JWT.</code></pre><h3>Functions</h3><p>jwt_value_error_t jwt_header_set (jwt_t *jwt, jwt_value_t *value) Set a value in the header of a JWT. jwt_value_error_t jwt_header_get (jwt_t *jwt, jwt_value_t *value) Get a value from the header of a JWT. jwt_value_error_t jwt_header_del (jwt_t *jwt, const char *header) Delete a value from the header of a JWT. jwt_value_error_t jwt_claim_set (jwt_t *jwt, jwt_value_t *value) Set a value in the claims of a JWT. jwt_value_error_t jwt_claim_get (jwt_t *jwt, jwt_value_t *value) Get a value from the claims of a JWT. jwt_value_error_t jwt_claim_del (jwt_t *jwt, const char *claim) Delete a value from the claims of a JWT.</p><h2>Detailed Description</h2>
<p>For most usage, setting values in the builder object is enough to provide all the information you would like set in a JWT token. However, if some information is dynamic, meaning it is only known at the time the token is created, then you can provide this during the builder callback on the <b>jwt_t</b> object.</p>

<p>When verifying a token, the checker callback should not modify the <b>jwt_t</b> object at all. Access to the <b>jwt_t</b> is provided only to allow additional validation beyond LibJWT's internal checks.</p> <h2>Typedef Documentation</h2> <h3>typedef int(* jwt_callback_t) (<b>jwt_t</b> *, <b>jwt_config_t</b> *)</h3>
<p>General callback for generation and verification of JWT.</p> <h3>typedef struct jwt <b>jwt_t</b></h3>
<p>Opaque JWT object. Used in callbacks when generating or verifying a JWT</p> <h2>Function Documentation</h2> <h3><b>jwt_value_error_t</b> jwt_claim_del (<b>jwt_t</b> * jwt, const char * claim)</h3>
<p>Delete a value from the claims of a JWT.</p>
<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a <b>jwt_t</b> token, previously created with jwt_create()
<br/>
<i>claim</i> The name of the claim to delete, or NULL to clear all claims</p>
<p><b>Returns</b></p>
<p>A <b>jwt_value_error_t</b> value, JWT_VALUE_ERR_NONE being success.</p> <h3><b>jwt_value_error_t</b> jwt_claim_get (<b>jwt_t</b> * jwt, <b>jwt_value_t</b> * value)</h3>
<p>Get a value from the claims of a JWT.</p>
<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a <b>jwt_t</b> token, previously created with jwt_create()
<br/>
<i>value</i> A <b>jwt_value_t</b> structure with relevant actions filled in</p>
<p><b>Returns</b></p>
<p>A <b>jwt_value_error_t</b> value, JWT_VALUE_ERR_NONE being success. The value.error field will match this return value.</p> <h3><b>jwt_value_error_t</b> jwt_claim_set (<b>jwt_t</b> * jwt, <b>jwt_value_t</b> * value)</h3>
<p>Set a value in the claims of a JWT.</p>
<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a <b>jwt_t</b> token, previously created with jwt_create()
<br/>
<i>value</i> A <b>jwt_value_t</b> structure with relevant actions filled in</p>
<p><b>Returns</b></p>
<p>A <b>jwt_value_error_t</b> value, JWT_VALUE_ERR_NONE being success. The value.error field will match this return value.</p> <h3><b>jwt_value_error_t</b> jwt_header_del (<b>jwt_t</b> * jwt, const char * header)</h3>
<p>Delete a value from the header of a JWT.</p>
<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a <b>jwt_t</b> token, previously created with jwt_create()
<br/>
<i>header</i> The name of the header to delete, or NULL to clear the entire header</p>
<p><b>Returns</b></p>
<p>A <b>jwt_value_error_t</b> value, JWT_VALUE_ERR_NONE being success.</p> <h3><b>jwt_value_error_t</b> jwt_header_get (<b>jwt_t</b> * jwt, <b>jwt_value_t</b> * value)</h3>
<p>Get a value from the header of a JWT.</p>
<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a <b>jwt_t</b> token, previously created with jwt_create()
<br/>
<i>value</i> A <b>jwt_value_t</b> structure with relevant actions filled in</p>
<p><b>Returns</b></p>
<p>A <b>jwt_value_error_t</b> value, JWT_VALUE_ERR_NONE being success. The value.error field will match this return value.</p> <h3><b>jwt_value_error_t</b> jwt_header_set (<b>jwt_t</b> * jwt, <b>jwt_value_t</b> * value)</h3>
<p>Set a value in the header of a JWT.</p>
<p><b>Parameters</b></p>
<p><i>jwt</i> Pointer to a <b>jwt_t</b> token, previously created with jwt_create()
<br/>
<i>value</i> A <b>jwt_value_t</b> structure with relevant actions filled in</p>
<p><b>Returns</b></p>
<p>A <b>jwt_value_error_t</b> value, JWT_VALUE_ERR_NONE being success. The value.error field will match this return value.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
