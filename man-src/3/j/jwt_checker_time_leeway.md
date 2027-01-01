---
title: "jwt_checker_time_leeway(3)"
name: "jwt_checker_time_leeway"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_checker_time_leeway/"
description: "jwt_claims_checker_grp – Checker Functions"
---

<p>jwt_claims_checker_grp – Checker Functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>const char * jwt_checker_claim_get (jwt_checker_t *checker, jwt_claims_t type) Get the value of a validation claim. int jwt_checker_claim_set (jwt_checker_t *checker, jwt_claims_t type, const char *value) Set the value of a validation claim. int jwt_checker_claim_del (jwt_checker_t *checker, jwt_claims_t type) Delete the value of a validation claim. int jwt_checker_time_leeway (jwt_checker_t *checker, jwt_claims_t claim, time_t secs) Setup the exp or nbf claim leeway values.</p><h2>Detailed Description</h2>
<p>For a checker object, claims will be used to verify the token. This verification is very simplistic and only supports standards-defined claims like nbf, iss, etc. Even for some of these, LibJWT can only perform simple time or string comparison. For example, if you wanted to accept tokens from multiple issuers, you would need to handle that yourself, most likely in a callback.</p>

<p>This is a list of the claims that LibJWT can check on its own, and the method that is used to decide success:</p>

<p>Claim Type Comparison for Validation exp Timestamp exp &gt; (now + leeway) nbf Timestamp nbf &lt;= (now - leeway) iss String !strcmp(iss, userval) aud String !strcmp(aud, userval) sub String !strcmp(sub, userval)</p>

<p><b>Note</b></p>
<p>The checker object does not evaluate any values in the header with the exception of the alg element when validating a token. Anything you need to do there can be done in a callback with the <b>jwt_t</b>.</p> <h2>Function Documentation</h2> <h3>int jwt_checker_claim_del (<b>jwt_checker_t</b> * checker, <b>jwt_claims_t</b> type)</h3>
<p>Delete the value of a validation claim.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>type</i> One of JWT_CLAIM_ISS, JWT_CLAIM_AUD, or JWT_CLAIM_SUB</p>
<p><b>Returns</b></p>
<p>0 on success, any other value is an error</p> <h3>const char * jwt_checker_claim_get (<b>jwt_checker_t</b> * checker, <b>jwt_claims_t</b> type)</h3>
<p>Get the value of a validation claim.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>type</i> One of JWT_CLAIM_ISS, JWT_CLAIM_AUD, or JWT_CLAIM_SUB</p>
<p><b>Returns</b></p>
<p>A string representation of the claim, or NULL if it isn't set</p> <h3>int jwt_checker_claim_set (<b>jwt_checker_t</b> * checker, <b>jwt_claims_t</b> type, const char * value)</h3>
<p>Set the value of a validation claim.</p>
<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>type</i> One of JWT_CLAIM_ISS, JWT_CLAIM_AUD, or JWT_CLAIM_SUB
<br/>
<i>value</i> A string to set as the new value of the validation</p>
<p><b>Returns</b></p>
<p>0 on success, any other value is an error</p> <h3>int jwt_checker_time_leeway (<b>jwt_checker_t</b> * checker, <b>jwt_claims_t</b> claim, time_t secs)</h3>
<p>Setup the exp or nbf claim leeway values. This allows you to set a leeway for exp and nbf claims to account for any skew. The value is in seconds.</p>

<p>To disable either one, set the secs to -1.</p>

<p><b>Parameters</b></p>
<p><i>checker</i> Pointer to a checker object
<br/>
<i>claim</i> One of JWT_CLAIM_NBF or JWT_CLAIM_EXP
<br/>
<i>secs</i> The number of seconds of leeway to account for being valid</p>
<p><b>Returns</b></p>
<p>0 on success, any other value is an error</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
