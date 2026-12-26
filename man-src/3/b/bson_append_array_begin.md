---

title: "bson_append_array_begin(3)"
name: "bson_append_array_begin"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_array_begin/"
description: "bson_append_array_begin – This function is a deprecated alias of bson_append_array_unsafe_begin()."
---

<p><b>Warning:</b></p> <p>Deprecated since version 2.3.0: Use bson_append_array_builder_begin to safely generate array keys (&quot;0&quot;, &quot;1&quot;, &quot;2&quot;, ...) or bson_append_array_unsafe_begin() to manually provide keys.</p>
<h2>SYNOPSIS</h2>
<pre><code>#define BSON_APPEND_ARRAY_BEGIN(b, key, child) \
   bson_append_array_begin (b, key, (int) strlen (key), child)
bool
bson_append_array_begin (bson_t *bson,
                         const char *key,
                         int key_length,
                         bson_t *child);</code></pre><h2>DESCRIPTION</h2>
<p>This function is a deprecated alias of bson_append_array_unsafe_begin().</p>
<p>Consider using bson_array_builder_t to append an array without needing to generate array element keys.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_t
bson_append_array_unsafe_begin()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
