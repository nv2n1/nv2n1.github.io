---

title: "bson_vsnprintf(3)"
name: "bson_vsnprintf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vsnprintf/"
description: "bson_vsnprintf – Like bson_snprintf() but allows for variadic parameters."
---

<pre><code>int
bson_vsnprintf (char *str, size_t size, const char *format, va_list ap);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>str</b>: A location for the resulting string.</li> <li><b>size</b>: The size of str in bytes.</li> <li><b>format</b>: A printf style format string.</li> <li><b>ap</b>: A va_list of parameters for the format.</li>
</ul><h2>DESCRIPTION</h2>
<p>Like bson_snprintf() but allows for variadic parameters.</p> <h2>RETURNS</h2>
<p>The number of bytes written to <b>str</b> excluding the <b>\0</b> byte.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
