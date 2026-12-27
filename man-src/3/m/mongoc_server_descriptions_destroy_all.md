---
title: "mongoc_server_descriptions_destroy_all(3)"
name: "mongoc_server_descriptions_destroy_all"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_descriptions_destroy_all/"
description: "mongoc_server_descriptions_destroy_all – Frees the array of mongoc_server_description_t structs returned by mongoc_client_get_server_descriptions()."
---

<pre><code>void
mongoc_server_descriptions_destroy_all (mongoc_server_description_t **sds,
                                        size_t n);</code></pre><p>Frees the array of mongoc_server_description_t structs returned by mongoc_client_get_server_descriptions().</p><h2>PARAMETERS</h2> <ul> <li><b>sds</b>: The array of server descriptions.</li> <li><b>n</b>: The number of elements in <b>sds</b>.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
