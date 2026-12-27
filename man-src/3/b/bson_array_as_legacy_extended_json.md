---
title: "bson_array_as_legacy_extended_json(3)"
name: "bson_array_as_legacy_extended_json"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_array_as_legacy_extended_json/"
description: "bson_array_as_legacy_extended_json() encodes bson as a UTF-8 string using libbson's Legacy Extended JSON."
---

<pre><code>char *
bson_array_as_legacy_extended_json (const bson_t *bson, size_t *length)</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>length</b>: An optional location for the length of the resulting string.</li>
</ul><h2>DESCRIPTION</h2>
<p>bson_array_as_legacy_extended_json() encodes <b>bson</b> as a UTF-8 string using libbson's Legacy Extended JSON. The outermost element is encoded as a JSON array (<b>[ ... ]</b>), rather than a JSON document (<b>{ ... }</b>). This function is superseded by bson_array_as_canonical_extended_json() and bson_array_as_relaxed_extended_json(), which use the same MongoDB Extended JSON format &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md&gt; as all other MongoDB drivers.</p>
<p>The caller is responsible for freeing the resulting UTF-8 encoded string by calling bson_free() with the result.</p>
<p>If non-NULL, <b>length</b> will be set to the length of the result in bytes.</p> <h2>RETURNS</h2>
<p>If successful, a newly allocated UTF-8 encoded string and <b>length</b> is set.</p>
<p>Upon failure, NULL is returned.</p> <h2>EXAMPLE</h2> 
<pre>bson_t *b = BCON_NEW(&quot;0&quot;, BCON_INT32(1), &quot;1&quot;, BCON_UTF8(&quot;bar&quot;));
// The document for an array is a normal BSON document with integer values for the keys, starting with 0 and
// continuing sequentially.
char *str = bson_array_as_legacy_extended_json(b, NULL);
printf(&quot;Legacy Extended JSON array: %s\n&quot;, str);
// Prints:
// Legacy Extended JSON array: [ 1, &quot;bar&quot; ]
bson_free(str);
bson_destroy(b);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
