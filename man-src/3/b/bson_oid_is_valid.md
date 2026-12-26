---

title: "bson_oid_is_valid(3)"
name: "bson_oid_is_valid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_is_valid/"
description: "bson_oid_is_valid – Checks if a string containing a hex encoded string is a valid BSON ObjectID."
---

<pre><code>bool
bson_oid_is_valid (const char *str, size_t length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>str</b>: A string.</li> <li><b>length</b>: The length of <b>str</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Checks if a string containing a hex encoded string is a valid BSON ObjectID.</p> <h2>RETURNS</h2>
<p>true if <b>str</b> could be parsed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
