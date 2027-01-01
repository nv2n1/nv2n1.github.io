---
title: "jwt_builder_time_offset(3)"
name: "jwt_builder_time_offset"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_builder_time_offset/"
description: "jwt_claims_builder_grp – Builder Functions"
---

<p>jwt_claims_builder_grp – Builder Functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>jwt_value_error_t jwt_builder_header_set (jwt_builder_t *builder, jwt_value_t *value) Set a header in a builder object. jwt_value_error_t jwt_builder_header_get (jwt_builder_t *builder, jwt_value_t *value) Get a header from a builder object. jwt_value_error_t jwt_builder_header_del (jwt_builder_t *builder, const char *header) Delete a header from a builder object. jwt_value_error_t jwt_builder_claim_set (jwt_builder_t *builder, jwt_value_t *value) Set a claim in a builder object. jwt_value_error_t jwt_builder_claim_get (jwt_builder_t *builder, jwt_value_t *value) Get a claim from a builder object. jwt_value_error_t jwt_builder_claim_del (jwt_builder_t *builder, const char *claim) Delete a header from a builder object. int jwt_builder_time_offset (jwt_builder_t *builder, jwt_claims_t claim, time_t secs) Disable, or enable and set the nbf or exp time offsets.</p><h2>Detailed Description</h2>
<p>For the builder function, you can create a set of values in the header and payload that will be copied verbatim to any token generated from it. The special claims, nbf and exp, can be handled more dynamically by LibJWT, if they are enabled (see jwt_builder_time_offset).</p>

<p>For any claims that you want to handle on a per token basis (e.g. you may want a different sub depending on the user context), this can be done in a callback on the <b>jwt_t</b> object.</p>

<p>These functions rely on the <b>Setters</b> macros to better handle the data being passed to them.</p> <h2>Function Documentation</h2> <h3><b>jwt_value_error_t</b> jwt_builder_claim_del (<b>jwt_builder_t</b> * builder, const char * claim)</h3>
<p>Delete a header from a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>claim</i> Name of the claim delete</p>
<p><b>Returns</b></p>
<p>JWT_VALUE_ERR_NONE on success, one of the <b>jwt_value_error_t</b> return on error.</p> <h3><b>jwt_value_error_t</b> jwt_builder_claim_get (<b>jwt_builder_t</b> * builder, <b>jwt_value_t</b> * value)</h3>
<p>Get a claim from a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>value</i> Pointer to a <b>jwt_value_t</b> object representing the value to get</p>
<p><b>Returns</b></p>
<p>JWT_VALUE_ERR_NONE on success, one of the <b>jwt_value_error_t</b> return on error. Also, the relevant value.*_val will be set on success.</p> <h3><b>jwt_value_error_t</b> jwt_builder_claim_set (<b>jwt_builder_t</b> * builder, <b>jwt_value_t</b> * value)</h3>
<p>Set a claim in a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>value</i> Pointer to a <b>jwt_value_t</b> object representing the value to set</p>
<p><b>Returns</b></p>
<p>JWT_VALUE_ERR_NONE on success, one of the <b>jwt_value_error_t</b> return on error.</p> <h3><b>jwt_value_error_t</b> jwt_builder_header_del (<b>jwt_builder_t</b> * builder, const char * header)</h3>
<p>Delete a header from a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>header</i> Name of the header delete</p>
<p><b>Returns</b></p>
<p>JWT_VALUE_ERR_NONE on success, one of the <b>jwt_value_error_t</b> return on error.</p> <h3><b>jwt_value_error_t</b> jwt_builder_header_get (<b>jwt_builder_t</b> * builder, <b>jwt_value_t</b> * value)</h3>
<p>Get a header from a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>value</i> Pointer to a <b>jwt_value_t</b> object representing the value to get</p>
<p><b>Returns</b></p>
<p>JWT_VALUE_ERR_NONE on success, one of the <b>jwt_value_error_t</b> return on error. Also, the relevant value.*_val will be set on success.</p> <h3><b>jwt_value_error_t</b> jwt_builder_header_set (<b>jwt_builder_t</b> * builder, <b>jwt_value_t</b> * value)</h3>
<p>Set a header in a builder object.</p>
<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>value</i> Pointer to a <b>jwt_value_t</b> object representing the value to set</p>
<p><b>Returns</b></p>
<p>JWT_VALUE_ERR_NONE on success, one of the <b>jwt_value_error_t</b> return on error.</p> <h3>int jwt_builder_time_offset (<b>jwt_builder_t</b> * builder, <b>jwt_claims_t</b> claim, time_t secs)</h3>
<p>Disable, or enable and set the nbf or exp time offsets. The time offset is in seconds and will be added to now when a token is created. Negative values are not allowed. Setting the secs to 0 or less will disable adding the specified claim to the token.</p>

<p><b>Parameters</b></p>
<p><i>builder</i> Pointer to a builder object
<br/>
<i>claim</i> One of JWT_CLAIM_NBF or JWT_CLAIM_EXP
<br/>
<i>secs</i> Seconds of offset to add to now when generating the specified claim</p>
<p><b>Returns</b></p>
<p>0 on success, any other value for an error</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
