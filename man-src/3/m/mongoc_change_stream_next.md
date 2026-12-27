---
title: "mongoc_change_stream_next(3)"
name: "mongoc_change_stream_next"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_change_stream_next/"
description: "mongoc_change_stream_next – This function iterates the underlying cursor, setting bson to the next document."
---

<pre><code>bool
mongoc_change_stream_next (mongoc_change_stream_t *stream,
                           const bson_t **bson);</code></pre><p>This function iterates the underlying cursor, setting bson to the next document. This will block for a maximum of maxAwaitTimeMS milliseconds as specified in the options when created, or the default timeout if omitted. Data may be returned before the timeout. If no data is returned this function returns false.</p><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_change_stream_t.</li> <li><b>bson</b>: The location for the resulting document.</li>
</ul><h2>RETURNS</h2>
<p>This function returns true if a valid bson document was read from the stream. Otherwise, false if there was an error or no document was available.</p>
<p>Errors can be determined with the mongoc_change_stream_error_document() function.</p> <h2>LIFECYCLE</h2>
<p>Similar to mongoc_cursor_next() the lifetime of <b>bson</b> is until the next call to mongoc_change_stream_next(), so it needs to be copied to extend the lifetime.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
