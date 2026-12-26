---

title: "bson_utf8_next_char(3)"
name: "bson_utf8_next_char"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_utf8_next_char/"
description: "bson_utf8_next_char – Advances within utf8 to the next UTF-8 character, which may be multiple bytes offset from utf8."
---

<pre><code>const char *
bson_utf8_next_char (const char *utf8);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>utf8</b>: A UTF-8 encoded string.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Advances within <b>utf8</b> to the next UTF-8 character, which may be multiple bytes offset from <b>utf8</b>. A pointer to the next character is returned.</p>
<p>It is invalid to call this function on a string whose current character is <b>\0</b>.</p> <h2>RETURNS</h2>
<p>A pointer to the beginning of the next character in the UTF-8 encoded string.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
