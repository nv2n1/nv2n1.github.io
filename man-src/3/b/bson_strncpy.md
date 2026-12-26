---

title: "bson_strncpy(3)"
name: "bson_strncpy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strncpy/"
description: "bson_strncpy – Copies up to size bytes from src into dst."
---

<pre><code>void
bson_strncpy (char *dst, const char *src, size_t size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>dst</b>: The destination buffer.</li> <li><b>src</b>: The src buffer.</li> <li><b>size</b>: The number of bytes to copy into dst, which must be at least that size.</li>
</ul><h2>DESCRIPTION</h2>
<p>Copies up to <b>size</b> bytes from <b>src</b> into <b>dst</b>. <b>dst</b> must be at least <b>size</b> bytes in size. A trailing <b>\0</b> is always set.</p>
<p>Does nothing if <b>size</b> is zero.</p>
<p><b>bson_strncpy</b> matches the behavior of the C11 standard <b>strncpy_s</b>, rather than <b>strncpy</b>. This means that <b>bson_strncpy</b> always writes a null terminator to <b>dst</b>, even if <b>dst</b> is too short to fit the entire string from <b>src</b>. If there is additional space left in <b>dst</b> after copying <b>src</b>, <b>bson_strncpy</b> does not fill the remaining space with null characters.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
