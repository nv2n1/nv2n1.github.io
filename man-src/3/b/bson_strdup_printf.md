---

title: "bson_strdup_printf(3)"
name: "bson_strdup_printf"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strdup_printf/"
description: "bson_strdup_printf – This function performs a printf style format but into a newly allocated string."
---

<pre><code>char *
bson_strdup_printf (const char *format, ...);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>format</b>: A printf style format string.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function performs a printf style format but into a newly allocated string.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with bson_free().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
