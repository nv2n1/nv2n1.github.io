---
title: "mongoc_bulkwriteopts_set_bypassdocumentvalidation(3)"
name: "mongoc_bulkwriteopts_set_bypassdocumentvalidation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_bypassdocumentvalidation/"
description: "mongoc_bulkwriteopts_set_bypassdocumentvalidation – If bypassdocumentvalidation is true, allows the writes to opt out of document-level validation."
---

<pre><code>void
mongoc_bulkwriteopts_set_bypassdocumentvalidation (mongoc_bulkwriteopts_t *self, bool bypassdocumentvalidation);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>bypassdocumentvalidation</b> is true, allows the writes to opt out of document-level validation.</p>
<p>This option is only sent to the server if mongoc_bulkwriteopts_set_bypassdocumentvalidation() is called. The server's default value is false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
