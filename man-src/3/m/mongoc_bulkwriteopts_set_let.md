---
title: "mongoc_bulkwriteopts_set_let(3)"
name: "mongoc_bulkwriteopts_set_let"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_let/"
description: "mongoc_bulkwriteopts_set_let – let is a map of parameter names and values to apply to all operations within the bulk write."
---

<pre><code>void
mongoc_bulkwriteopts_set_let (mongoc_bulkwriteopts_t *self, const bson_t *let);</code></pre><h2>DESCRIPTION</h2>
<p><b>let</b> is a map of parameter names and values to apply to all operations within the bulk write. Value must be constant or closed expressions that do not reference document fields. Parameters can then be accessed as variables in an aggregate expression context (e.g. &quot;$$var&quot;).</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
