---

title: "bson_utf8_validate(3)"
name: "bson_utf8_validate"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_utf8_validate/"
description: "bson_utf8_validate – Validates that the content within utf8 is valid UTF-8 (by the RFC 3629 standard)."
---

<pre><code>bool
bson_utf8_validate (const char *utf8, size_t utf8_len, bool allow_null);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>utf8</b>: A string to verify.</li> <li><b>utf8_len</b>: The length of <b>utf8</b> in bytes.</li> <li><b>allow_null</b>: A bool indicating that embedded <b>\0</b> bytes are allowed.</li>
</ul><h2>DESCRIPTION</h2>
<p>Validates that the content within <b>utf8</b> is valid UTF-8 (by the RFC 3629 standard). If <b>allow_null</b> is <b>true</b>, then embedded NULL bytes are allowed (<b>\0</b>).</p> <h2>RETURNS</h2>
<p>true if <b>utf8</b> contains valid UTF-8.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
