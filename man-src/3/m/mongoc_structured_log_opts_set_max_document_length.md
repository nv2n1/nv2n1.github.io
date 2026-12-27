---
title: "mongoc_structured_log_opts_set_max_document_length(3)"
name: "mongoc_structured_log_opts_set_max_document_length"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_set_max_document_length/"
description: "mongoc_structured_log_opts_set_max_document_length – Sets a maximum length for BSON documents that appear serialized in JSON form as part of a structured log message."
---

<pre><code>bool
mongoc_structured_log_opts_set_max_document_length (mongoc_structured_log_opts_t *opts,
                                                    size_t max_document_length);</code></pre><p>Sets a maximum length for BSON documents that appear serialized in JSON form as part of a structured log message.</p><p>Serialized JSON will be truncated at this limit, interpreted as a count of UTF-8 encoded bytes. Truncation will be indicated with a ... suffix, the length of which is not included in the max document length. If truncation at the exact indicated length would split a valid UTF-8 sequence, we instead truncate the document earlier at the nearest boundary between code points.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>max_document_length</b>: Maximum length for each embedded JSON document, in bytes, not including an ellipsis (<b>...</b>) added to indicate truncation. Values near or above <b>INT_MAX</b> will be rejected.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> on success, or <b>false</b> if the supplied maximum length is too large.</p>
<p><b>See also:</b></p> <pre>Structured Logging
mongoc_structured_log_opts_set_max_document_length_from_env()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
