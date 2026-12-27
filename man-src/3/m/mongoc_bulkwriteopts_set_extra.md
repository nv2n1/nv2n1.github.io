---
title: "mongoc_bulkwriteopts_set_extra(3)"
name: "mongoc_bulkwriteopts_set_extra"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteopts_set_extra/"
description: "mongoc_bulkwriteopts_set_extra – Appends all fields in extra to the outgoing bulkWrite command."
---

<pre><code>void
mongoc_bulkwriteopts_set_extra (mongoc_bulkwriteopts_t *self, const bson_t *extra);</code></pre><h2>DESCRIPTION</h2>
<p>Appends all fields in <b>extra</b> to the outgoing <b>bulkWrite</b> command. Intended to support future server options. Prefer other <b>mongoc_bulkwriteopts_set_*</b> helpers to avoid unexpected option conflicts.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
