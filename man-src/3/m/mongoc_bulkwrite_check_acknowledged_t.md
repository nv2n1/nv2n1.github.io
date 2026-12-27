---
title: "mongoc_bulkwrite_check_acknowledged_t(3)"
name: "mongoc_bulkwrite_check_acknowledged_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_check_acknowledged_t/"
description: "mongoc_bulkwrite_check_acknowledged_t is returned by mongoc_bulkwrite_check_acknowledged()."
---

<pre><code>typedef struct {
   bool is_ok;           // true if no error
   bool is_acknowledged; // true if the previous call to `mongoc_bulkwrite_execute` used an acknowledged write concern
} mongoc_bulkwrite_check_acknowledged_t;</code></pre><h2>DESCRIPTION</h2>
<p>mongoc_bulkwrite_check_acknowledged_t is returned by mongoc_bulkwrite_check_acknowledged().</p>
<p><b>is_ok</b> is <b>false</b> if there was no previous call to mongoc_bulkwrite_execute() or if execution failed before the write concern could be determined.</p>
<p><b>is_acknowledged</b> is <b>true</b> if the previous mongoc_bulkwrite_execute() call used an acknowledged write concern.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
