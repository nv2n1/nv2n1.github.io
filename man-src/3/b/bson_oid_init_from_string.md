---

title: "bson_oid_init_from_string(3)"
name: "bson_oid_init_from_string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_init_from_string/"
description: "bson_oid_init_from_string – Parses the string containing hex encoded oid and initialize the bytes in oid."
---

<pre><code>void
bson_oid_init_from_string (bson_oid_t *oid, const char *str);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>oid</b>: A bson_oid_t.</li> <li><b>str</b>: A string containing a hex encoded version of the oid.</li>
</ul><h2>DESCRIPTION</h2>
<p>Parses the string containing hex encoded oid and initialize the bytes in <b>oid</b>.</p> <h2>EXAMPLE</h2> 
<pre>bson_oid_init_from_string (&amp;oid, &quot;012345678901234567890123&quot;);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
