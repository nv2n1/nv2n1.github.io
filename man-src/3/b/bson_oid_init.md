---

title: "bson_oid_init(3)"
name: "bson_oid_init"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_init/"
description: "bson_oid_init – Generates a new bson_oid_t using either context or the default bson_context_t."
---

<pre><code>void
bson_oid_init (bson_oid_t *oid, bson_context_t *context);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>oid</b>: A bson_oid_t.</li> <li><b>context</b>: An <i>optional</i> bson_context_t or NULL.</li>
</ul><h2>DESCRIPTION</h2>
<p>Generates a new bson_oid_t using either <b>context</b> or the default bson_context_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
