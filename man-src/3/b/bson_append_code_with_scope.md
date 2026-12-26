---

title: "bson_append_code_with_scope(3)"
name: "bson_append_code_with_scope"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_code_with_scope/"
description: "bson_append_code_with_scope – The bson_append_code_with_scope() function shall perform like bson_append_code() except it allows providing a scope to the javascript function in the form of a bson document."
---

<pre><code>#define BSON_APPEND_CODE_WITH_SCOPE(b, key, val, scope) \
   bson_append_code_with_scope (b, key, (int) strlen (key), val, scope)
bool
bson_append_code_with_scope (bson_t *bson,
                             const char *key,
                             int key_length,
                             const char *javascript,
                             const bson_t *scope);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>javascript</b>: A NULL-terminated UTF-8 encoded string containing the javascript fragment.</li> <li><b>scope</b>: Optional bson_t containing the scope for <b>javascript</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_code_with_scope() function shall perform like bson_append_code() except it allows providing a scope to the javascript function in the form of a bson document.</p>
<p>If <b>scope</b> is NULL, this function appends an element with BSON type &quot;code&quot;, otherwise with BSON type &quot;code with scope&quot;.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>javascript</b> and <b>scope</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
