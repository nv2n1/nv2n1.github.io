---
title: "mongoc_bulk_operation_get_write_concern(3)"
name: "mongoc_bulk_operation_get_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_get_write_concern/"
description: "mongoc_bulk_operation_get_write_concern – Fetches the write concern to be used for bulk."
---

<pre><code>const mongoc_write_concern_t *
mongoc_bulk_operation_get_write_concern (const mongoc_bulk_operation_t *bulk);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bulk</b>: A mongoc_bulk_operation_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the write concern to be used for <b>bulk</b>.</p> <h2>RETURNS</h2>
<p>A mongoc_write_concern_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
