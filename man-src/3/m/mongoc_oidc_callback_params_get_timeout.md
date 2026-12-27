---
title: "mongoc_oidc_callback_params_get_timeout(3)"
name: "mongoc_oidc_callback_params_get_timeout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_params_get_timeout/"
description: "mongoc_oidc_callback_params_get_timeout – Return a value comparable with System Clock <https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html> to determine when a timeout must occur."
---

<pre><code>const int64_t *
mongoc_oidc_callback_params_get_timeout (const mongoc_oidc_callback_params_t *params);</code></pre><p>Return a value comparable with System Clock &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt; to determine when a timeout must occur.</p><p>The return value is an absolute time point, not a duration. A callback can signal a timeout error using mongoc_oidc_callback_params_cancel_with_timeout(). Example:</p><pre><code>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params) {
   const int64_t *timeout = mongoc_oidc_callback_params_get_timeout (params);
   // NULL means "infinite" timeout.
   if (timeout &amp;&amp; bson_get_monotonic_time () &gt; *timeout) {
      return mongoc_oidc_callback_params_cancel_with_timeout (params);
   }
   // ... your code here ...
}</code></pre><p>A NULL (unset) return value means "infinite" timeout.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>params</b>: a mongoc_oidc_callback_params_t.</dd>
</dl><h2>RETURNS</h2>
<p>A value comparable with <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt;, or <b>NULL</b>.</p> <h2>LIFECYCLE</h2>
<p>The pointed-to <b>int64_t</b> is only valid for the duration of the invocation of the OIDC callback function.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_params_cancel_with_timeout()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
