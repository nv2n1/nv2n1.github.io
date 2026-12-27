---
title: "mongoc_bulkwriteopts_set_serverid(3)"
name: "mongoc_bulkwriteopts_set_serverid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_serverid/"
description: "mongoc_bulkwriteopts_set_serverid – Identifies which server to perform the operation."
---

<pre><code>void
mongoc_bulkwriteopts_set_serverid (mongoc_bulkwriteopts_t *self, uint32_t serverid);</code></pre><h2>DESCRIPTION</h2>
<p>Identifies which server to perform the operation. Intended for use by wrapping drivers that select a server before running the operation.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
