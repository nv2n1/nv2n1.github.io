---
title: "mongoc_find_and_modify_opts_new(3)"
name: "mongoc_find_and_modify_opts_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_new/"
description: "mongoc_find_and_modify_opts_new – Creates a newly allocated find and modify builder structure that is used to create a findAndModify command."
---

<pre><code>mongoc_find_and_modify_opts_t *
mongoc_find_and_modify_opts_new (void);</code></pre><h2>RETURNS</h2>
<p>Creates a newly allocated find and modify builder structure that is used to create a findAndModify command. This should be freed with mongoc_find_and_modify_opts_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
