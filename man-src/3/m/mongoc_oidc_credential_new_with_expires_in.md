---
title: "mongoc_oidc_credential_new_with_expires_in(3)"
name: "mongoc_oidc_credential_new_with_expires_in"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_credential_new_with_expires_in/"
description: "mongoc_oidc_credential_new_with_expires_in – Create a new mongoc_oidc_credential_t object which stores a copy of the provided OIDC access token and its expiry duration (in milliseconds)."
---

<pre><code>mongoc_oidc_credential_t *
mongoc_oidc_credential_new_with_expires_in (const char *access_token, int64_t expires_in)</code></pre><p>Create a new mongoc_oidc_credential_t object which stores a copy of the provided OIDC access token and its expiry duration (in milliseconds).</p><p>The expiry duration will be evaluated relative to the value returned by System Clock &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt; immediately after the callback function has returned.</p><p>To set an infinite expiry duration, use mongoc_oidc_credential_new().</p><p>Warning:</p><p>access_token is NOT directly validated by the driver.</p><h2>PARAMETERS</h2> <ul> <li><b>access_token</b>: an OIDC access token. Must not be <b>NULL</b>.</li> <li><b>expires_in</b>: a non-negative integer.</li>
</ul><h2>RETURNS</h2>
<p>A new mongoc_oidc_credential_t that must be freed with mongoc_oidc_credential_destroy(), or <b>NULL</b> when an invalid argument was given.</p>
<p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>mongoc_oidc_credential_t</dd>
</dl>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
