---
title: "jwt_claims_helpers_grp(3)"
name: "jwt_claims_helpers_grp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_claims_helpers_grp/"
description: "jwt_claims_helpers_grp – Utility Functions"
---

<p>jwt_claims_helpers_grp – Utility Functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Getters Setters</p><h3>Data Structures</h3><p>struct jwt_value_t Data type for get and set actions for JWT headers and claims.</p><h3>Enumerations</h3><p>enum jwt_value_type_t { JWT_VALUE_NONE = 0, JWT_VALUE_INT, JWT_VALUE_STR, JWT_VALUE_BOOL, JWT_VALUE_JSON, JWT_VALUE_INVALID } Value types for claims and headers. enum jwt_value_error_t { JWT_VALUE_ERR_NONE = 0, JWT_VALUE_ERR_EXIST, JWT_VALUE_ERR_NOEXIST, JWT_VALUE_ERR_TYPE, JWT_VALUE_ERR_INVALID, JWT_VALUE_ERR_NOMEM } Error values for header and claim requests. enum jwt_claims_t { JWT_CLAIM_ISS = 0x0001, JWT_CLAIM_SUB = 0x0002, JWT_CLAIM_AUD = 0x0004, JWT_CLAIM_EXP = 0x0008, JWT_CLAIM_NBF = 0x0010, JWT_CLAIM_IAT = 0x0020, JWT_CLAIM_JTI = 0x0040 } WFC defined claims.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>jwt_claims_t</b></h3>
<p>WFC defined claims.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWT_CLAIM_ISS </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.1 &quot;iss&quot;</dd> 
<dt><b><i>JWT_CLAIM_SUB </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.2 &quot;sub&quot;</dd> 
<dt><b><i>JWT_CLAIM_AUD </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.3 &quot;aud&quot;</dd> 
<dt><b><i>JWT_CLAIM_EXP </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.4 &quot;exp&quot;</dd> 
<dt><b><i>JWT_CLAIM_NBF </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.5 &quot;nbf&quot;</dd> 
<dt><b><i>JWT_CLAIM_IAT </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.6 &quot;iat&quot;</dd> 
<dt><b><i>JWT_CLAIM_JTI </i></b></dt> 
<dd>:page_facing_up: RFC-7519 Sec 4.1.7 &quot;jti&quot;</dd>
</dl> <h3>enum <b>jwt_value_error_t</b></h3>
<p>Error values for header and claim requests.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWT_VALUE_ERR_NONE </i></b></dt> 
<dd>No error, success</dd> 
<dt><b><i>JWT_VALUE_ERR_EXIST </i></b></dt> 
<dd>Item exists (when setting)</dd> 
<dt><b><i>JWT_VALUE_ERR_NOEXIST </i></b></dt> 
<dd>Item doesn't exist (when getting)</dd> 
<dt><b><i>JWT_VALUE_ERR_TYPE </i></b></dt> 
<dd>Item is not of the type requested</dd> 
<dt><b><i>JWT_VALUE_ERR_INVALID </i></b></dt> 
<dd>Invalid request (general error)</dd> 
<dt><b><i>JWT_VALUE_ERR_NOMEM </i></b></dt> 
<dd>Memory allocation error</dd>
</dl> <h3>enum <b>jwt_value_type_t</b></h3>
<p>Value types for claims and headers.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>JWT_VALUE_NONE </i></b></dt> 
<dd>No type (do not use this)</dd> 
<dt><b><i>JWT_VALUE_INT </i></b></dt> 
<dd>Integer</dd> 
<dt><b><i>JWT_VALUE_STR </i></b></dt> 
<dd>String</dd> 
<dt><b><i>JWT_VALUE_BOOL </i></b></dt> 
<dd>Boolean</dd> 
<dt><b><i>JWT_VALUE_JSON </i></b></dt> 
<dd>JSON String ({..} or [..])</dd> 
<dt><b><i>JWT_VALUE_INVALID </i></b></dt> 
<dd>Invalid (used internally)</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
