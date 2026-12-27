---
title: "mongoc_bulk_operation_set_comment(3)"
name: "mongoc_bulk_operation_set_comment"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_set_comment/"
description: "mongoc_bulk_operation_set_comment – Assigns a comment to attach to all commands executed as part of this bulk."
---

<pre><code>void
mongoc_bulk_operation_set_comment (
   mongoc_bulk_operation_t *bulk, const bson_value_t *comment);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to associate with this bulk write.</li>
</ul><h2>DESCRIPTION</h2>
<p>Assigns a comment to attach to all commands executed as part of this bulk. The comment will appear in log messages, profiler output, and currentOp output. Comments for write commands are only supported by MongoDB 4.4+.</p>
<p>It is prohibited to call this function after adding operations to the bulk.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
