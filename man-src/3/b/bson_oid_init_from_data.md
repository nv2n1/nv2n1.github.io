---

title: "bson_oid_init_from_data(3)"
name: "bson_oid_init_from_data"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_init_from_data/"
description: "bson_oid_init_from_data – Initializes a bson_oid_t using the raw buffer provided."
---

<pre><code>void
bson_oid_init_from_data (bson_oid_t *oid, const uint8_t *data);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>oid</b>: A bson_oid_t.</li> <li><b>data</b>: A buffer containing 12 bytes for the oid.</li>
</ul><h2>DESCRIPTION</h2>
<p>Initializes a bson_oid_t using the raw buffer provided.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
