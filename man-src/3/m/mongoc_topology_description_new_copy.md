---
title: "mongoc_topology_description_new_copy(3)"
name: "mongoc_topology_description_new_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_new_copy/"
description: "mongoc_topology_description_new_copy – Performs a deep copy of description."
---

<pre><code>mongoc_topology_description_t *
mongoc_topology_description_new_copy (
   const mongoc_topology_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_topology_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Performs a deep copy of <b>description</b>.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated copy of <b>description</b> that should be freed with mongoc_topology_description_destroy() when no longer in use. Returns NULL if <b>description</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
