---
title: "mongoc_find_and_modify_opts_destroy(3)"
name: "mongoc_find_and_modify_opts_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_destroy/"
description: "mongoc_find_and_modify_opts_destroy – Frees all resources associated with the find and modify builder structure."
---

<pre><code>void
mongoc_find_and_modify_opts_destroy (
   mongoc_find_and_modify_opts_t *find_and_modify_opts);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>find_and_modify_opts</b>: A mongoc_find_and_modify_opts_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees all resources associated with the find and modify builder structure. Does nothing if <b>find_and_modify_opts</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
