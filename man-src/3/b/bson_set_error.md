---

title: "bson_set_error(3)"
name: "bson_set_error"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_set_error/"
description: "bson_set_error – This is a helper function to set the parameters of a bson_error_t."
---

<pre><code>void
bson_set_error (
   bson_error_t *error, uint32_t domain, uint32_t code, const char *format, ...);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>error</b>: A bson_error_t.</li> <li><b>domain</b>: A <b>uint32_t</b>.</li> <li><b>code</b>: A <b>uint32_t</b>.</li> <li><b>format</b>: A <b>printf()</b> style format string.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a helper function to set the parameters of a bson_error_t. It handles the case where <b>error</b> is NULL by doing nothing.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
