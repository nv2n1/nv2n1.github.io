---

title: "bson_utf8_from_unichar(3)"
name: "bson_utf8_from_unichar"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_utf8_from_unichar/"
description: "bson_utf8_from_unichar – Converts a single unicode character to a multi-byte UTF-8 sequence."
---

<pre><code>void
bson_utf8_from_unichar (bson_unichar_t unichar, char utf8[6], uint32_t *len);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>unichar</b>: A bson_unichar_t.</li> <li><b>utf8</b>: A location for the utf8 sequence.</li> <li><b>len</b>: A location for the number of bytes in the resulting utf8 sequence.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts a single unicode character to a multi-byte UTF-8 sequence. The result is stored in <b>utf8</b> and the number of bytes used in <b>len</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
