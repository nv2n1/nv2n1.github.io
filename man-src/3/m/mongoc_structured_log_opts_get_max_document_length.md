---
title: "mongoc_structured_log_opts_get_max_document_length(3)"
name: "mongoc_structured_log_opts_get_max_document_length"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_get_max_document_length/"
description: "mongoc_structured_log_opts_get_max_document_length – Returns the current maximum document length set in opts, as a size_t."
---

<pre><code>size_t
mongoc_structured_log_opts_get_max_document_length (const mongoc_structured_log_opts_t *opts);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</dd>
</dl><h2>RETURNS</h2>
<p>Returns the current maximum document length set in <b>opts</b>, as a <b>size_t</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
