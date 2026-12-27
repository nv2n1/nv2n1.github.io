---
title: "mongoc_bulkwritereturn_t(3)"
name: "mongoc_bulkwritereturn_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwritereturn_t/"
description: "mongoc_bulkwritereturn_t is returned by mongoc_bulkwrite_execute()."
---

<pre><code>typedef struct {
  mongoc_bulkwriteresult_t *res;    // NULL if no known successful writes or write was unacknowledged.
  mongoc_bulkwriteexception_t *exc; // NULL if no error.
} mongoc_bulkwritereturn_t;</code></pre><h2>DESCRIPTION</h2>
<p>mongoc_bulkwritereturn_t is returned by mongoc_bulkwrite_execute().</p>
<p><b>res</b> or <b>exc</b> may outlive the mongoc_bulkwrite_t that was executed.</p>
<p><b>res</b> is NULL if the mongoc_bulkwrite_t has no known successful writes or was executed with an unacknowledged write concern.</p>
<p><b>res</b> must be freed with mongoc_bulkwriteresult_destroy().</p>
<p><b>exc</b> is NULL if no error occurred.</p>
<p><b>exc</b> must be freed with mongoc_bulkwriteexception_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
