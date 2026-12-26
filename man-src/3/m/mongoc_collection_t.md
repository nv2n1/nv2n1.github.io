---
title: "mongoc_collection_t(3)"
name: "mongoc_collection_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_t/"
description: "mongoc_collection_t provides access to a MongoDB collection."
---

<pre><code>typedef struct _mongoc_collection_t mongoc_collection_t;</code></pre><p>mongoc_collection_t provides access to a MongoDB collection. This handle is useful for actions for most CRUD operations, I.e. insert, update, delete, find, etc.</p><h2>READ PREFERENCES AND WRITE CONCERNS</h2>
<p>Read preferences and write concerns are inherited from the parent client. They can be overridden by set_* commands if so desired.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
