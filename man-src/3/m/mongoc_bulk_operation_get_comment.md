---
title: "mongoc_bulk_operation_get_comment(3)"
name: "mongoc_bulk_operation_get_comment"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_get_comment/"
description: "mongoc_bulk_operation_get_comment – Retrieves the comment to attach to all commands executed as part of this bulk."
---

<pre><code>const bson_value_t*
mongoc_bulk_operation_get_comment (const mongoc_bulk_operation_t *bulk);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bulk</b>: A mongoc_bulk_operation_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the comment to attach to all commands executed as part of this bulk. The comment will appear in log messages, profiler output, and currentOp output.</p> <h2>RETURNS</h2>
<p>A bson_value_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
