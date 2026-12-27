---
title: "mongoc_find_and_modify_opts_get_bypass_document_validation(3)"
name: "mongoc_find_and_modify_opts_get_bypass_document_validation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_get_bypass_document_validation/"
description: "mongoc_find_and_modify_opts_get_bypass_document_validation – Returns true if mongoc_find_and_modify_opts_set_bypass_document_validation() was called previously on opts."
---

<pre><code>bool
mongoc_find_and_modify_opts_get_bypass_document_validation (
   const mongoc_find_and_modify_opts_t *opts);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_find_and_modify_opts_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns true if mongoc_find_and_modify_opts_set_bypass_document_validation() was called previously on <b>opts</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
