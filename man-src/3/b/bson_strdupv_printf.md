---

title: "bson_strdupv_printf(3)"
name: "bson_strdupv_printf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strdupv_printf/"
description: "bson_strdupv_printf – This function is like bson_strdup_printf() except takes a va_list of parameters."
---

<pre><code>char *
bson_strdupv_printf (const char *format, va_list args);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>format</b>: A printf style format string.</li> <li><b>args</b>: A va_list.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is like bson_strdup_printf() except takes a va_list of parameters.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with bson_free().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
