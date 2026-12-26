---

title: "bson_oid_to_string(3)"
name: "bson_oid_to_string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_to_string/"
description: "bson_oid_to_string – Converts oid into a hex encoded string."
---

<pre><code>void
bson_oid_to_string (const bson_oid_t *oid, char str[25]);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>oid</b>: A bson_oid_t.</li> <li><b>str</b>: A location for the resulting string.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts <b>oid</b> into a hex encoded string.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
