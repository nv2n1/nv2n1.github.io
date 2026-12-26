---

title: "bson_snprintf(3)"
name: "bson_snprintf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_snprintf/"
description: "bson_snprintf – This is a portable wrapper around snprintf()."
---

<pre><code>int
bson_snprintf (char *str, size_t size, const char *format, ...);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>str</b>: The destination buffer.</li> <li><b>size</b>: The size of <b>str</b>.</li> <li><b>format</b>: A printf style format string.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a portable wrapper around <b>snprintf()</b>. It also enforces a trailing <b>\0</b> in the resulting string.</p> <h2>RETURNS</h2>
<p>The number of bytes written to <b>str</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
