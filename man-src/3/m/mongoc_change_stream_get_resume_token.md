---
title: "mongoc_change_stream_get_resume_token(3)"
name: "mongoc_change_stream_get_resume_token"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_change_stream_get_resume_token/"
description: "mongoc_change_stream_get_resume_token – This function returns the cached resume token, which may be passed as either the resumeAfter or startAfter option of a watch function to start a new change stream from the same..."
---

<pre><code>const bson_t *
mongoc_change_stream_get_resume_token (mongoc_change_stream_t *stream);</code></pre><p>This function returns the cached resume token, which may be passed as either the resumeAfter or startAfter option of a watch function to start a new change stream from the same point.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_change_stream_t.</dd>
</dl><h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that should not be modified or freed.</p>
<p>Returns <b>NULL</b> if no resume token is available. This is possible if the change stream has not been iterated and neither <b>resumeAfter</b> nor <b>startAfter</b> options were specified in the <b>watch</b> function.</p> <h2>LIFECYCLE</h2>
<p>The returned <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; is valid for the lifetime of <b>stream</b> and its data may be updated if mongoc_change_stream_next() is called after this function. The value may be copied to extend its lifetime or preserve the current resume token.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
