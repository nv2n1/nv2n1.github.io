---
title: "mongoc_bulkwriteexception_error(3)"
name: "mongoc_bulkwriteexception_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteexception_error/"
description: "mongoc_bulkwriteexception_error – Returns true and sets error if there was a top-level error."
---

<pre><code>bool
mongoc_bulkwriteexception_error (const mongoc_bulkwriteexception_t *self, bson_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>Returns true and sets <b>error</b> if there was a top-level error. Returns false if there was no top-level error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
