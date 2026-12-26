---

title: "bson_oid_equal(3)"
name: "bson_oid_equal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_equal/"
description: "bson_oid_equal – Checks if two bson_oid_t contain the same bytes."
---

<pre><code>bool
bson_oid_equal (const bson_oid_t *oid1, const bson_oid_t *oid2);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>oid1</b>: A bson_oid_t.</li> <li><b>oid2</b>: A bson_oid_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Checks if two bson_oid_t contain the same bytes.</p> <h2>RETURNS</h2>
<p>true if they are equal, otherwise false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
