---

title: "bson_utf8_escape_for_json(3)"
name: "bson_utf8_escape_for_json"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_utf8_escape_for_json/"
description: "bson_utf8_escape_for_json – Allocates a new string matching utf8 except that special characters in JSON are escaped."
---

<pre><code>char *
bson_utf8_escape_for_json (const char *utf8, ssize_t utf8_len);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>utf8</b>: A UTF-8 encoded string.</li> <li><b>utf8_len</b>: The length of <b>utf8</b> in bytes or -1 if it is NULL terminated.</li>
</ul><h2>DESCRIPTION</h2>
<p>Allocates a new string matching <b>utf8</b> except that special characters in JSON are escaped. The resulting string is also UTF-8 encoded.</p>
<p>Both &quot; and \ characters will be backslash-escaped. If a NUL byte is found before <b>utf8_len</b> bytes, it is converted to &quot;\u0000&quot;. Other non-ASCII characters in the input are preserved.</p>
<p>The two-byte sequence &quot;C0 80&quot; is also interpreted as an internal NUL, for historical reasons. This sequence is considered invalid according to RFC3629.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with bson_free() when <b>utf8</b> is a valid UTF-8 string, or <b>NULL</b> if the (possibly invalid UTF-8) string could not be escaped.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
