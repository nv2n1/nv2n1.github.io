---
title: "bson_as_json_with_opts(3)"
name: "bson_as_json_with_opts"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_as_json_with_opts/"
description: "bson_as_json_with_opts() encodes bson as a UTF-8 string in the MongoDB Extended JSON format..."
---

<pre><code>char *
bson_as_json_with_opts (const bson_t *bson, size_t *length, const bson_json_opts_t *opts);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>length</b>: An optional location for the length of the resulting string.</li> <li><b>opts</b>: A bson_json_opts_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>bson_as_json_with_opts() encodes <b>bson</b> as a UTF-8 string in the MongoDB Extended JSON format &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md&gt; or libbson's Legacy Extended JSON.</p>
<p>The caller is responsible for freeing the resulting UTF-8 encoded string by calling bson_free() with the result.</p>
<p>If non-NULL, <b>length</b> will be set to the length of the result in bytes.</p>
<p>The <b>opts</b> structure is used to pass options for the encoding process. Please refer to the documentation of bson_json_opts_t for more details.</p> <h2>RETURNS</h2>
<p>If successful, a newly allocated UTF-8 encoded string and <b>length</b> is set.</p>
<p>Upon failure, NULL is returned.</p> <h2>EXAMPLE</h2> 
<pre>bson_t *b = BCON_NEW(&quot;foo&quot;, BCON_INT32(123));
bson_json_opts_t *opts = bson_json_opts_new(BSON_JSON_MODE_CANONICAL, BSON_MAX_LEN_UNLIMITED);
char *str = bson_as_json_with_opts(b, NULL, opts);
printf(&quot;Canonical Extended JSON: %s\n&quot;, str);
// Prints:
// Canonical Extended JSON: { &quot;foo&quot; : { &quot;$numberInt&quot; : &quot;123&quot; } }
bson_free(str);
bson_json_opts_destroy(opts);
bson_destroy(b);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
