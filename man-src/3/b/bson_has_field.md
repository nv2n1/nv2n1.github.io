---

title: "bson_has_field(3)"
name: "bson_has_field"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_has_field/"
description: "bson_has_field – Checks to see if key contains an element named key."
---

<pre><code>bool
bson_has_field (const bson_t *bson, const char *key);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: A string containing the name of the field to check for.</li>
</ul><h2>DESCRIPTION</h2>
<p>Checks to see if key contains an element named <b>key</b>. This also accepts &quot;dotkey&quot; notation such as &quot;a.b.c.d&quot;.</p> <h2>RETURNS</h2>
<p>true if <b>key</b> was found within <b>bson</b>; otherwise false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
