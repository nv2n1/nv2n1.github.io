---
title: "mongoc_structured_log_opts_destroy(3)"
name: "mongoc_structured_log_opts_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_destroy/"
description: "mongoc_structured_log_opts_destroy – This function releases all resources associated with a mongoc_structured_log_opts_t."
---

<pre><code>void
mongoc_structured_log_opts_destroy (mongoc_structured_log_opts_t *opts);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: Pointer to a mongoc_structured_log_opts_t allocated with mongoc_structured_log_opts_new(), or NULL.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function releases all resources associated with a mongoc_structured_log_opts_t. Does nothing if <b>opts</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
