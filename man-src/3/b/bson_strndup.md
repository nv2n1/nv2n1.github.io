---

title: "bson_strndup(3)"
name: "bson_strndup"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strndup/"
description: "bson_strndup – Allocates a new string and copies up to n_bytes from str into it."
---

<pre><code>char *
bson_strndup (const char *str, size_t n_bytes);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>str</b>: A string to copy.</li> <li><b>n_bytes</b>: A size_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Allocates a new string and copies up to <b>n_bytes</b> from <b>str</b> into it. A trailing <b>\0</b> is always set.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with bson_free().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
