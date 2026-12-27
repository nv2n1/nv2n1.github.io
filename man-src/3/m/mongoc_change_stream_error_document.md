---
title: "mongoc_change_stream_error_document(3)"
name: "mongoc_change_stream_error_document"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_change_stream_error_document/"
description: "mongoc_change_stream_error_document – Checks if an error has occurred when creating or iterating over a change stream."
---

<pre><code>bool
mongoc_change_stream_error_document (mongoc_change_stream_t *stream,
                                     bson_error_t *err,
                                     const bson_t **reply);</code></pre><p>Checks if an error has occurred when creating or iterating over a change stream.</p><p>Similar to mongoc_cursor_error_document() if the error has occurred client-side then the reply will be set to an empty BSON document. If the error occurred server-side, reply is set to the server's reply document.</p><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_change_stream_t.</li> <li><b>err</b>: An optional location for a bson_error_t or <b>NULL</b>.</li> <li><b>reply</b>: A location for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>A boolean indicating if there was an error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
