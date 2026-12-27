---
title: "mongoc_bulkwrite_serverid_t(3)"
name: "mongoc_bulkwrite_serverid_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_serverid_t/"
description: "mongoc_bulkwrite_serverid_t is returned by mongoc_bulkwrite_serverid()."
---

<pre><code>typedef struct {
   bool is_ok;        // true if no error
   uint32_t serverid; // the server ID last used in `mongoc_bulkwrite_execute`
} mongoc_bulkwrite_serverid_t;</code></pre><h2>DESCRIPTION</h2>
<p>mongoc_bulkwrite_serverid_t is returned by mongoc_bulkwrite_serverid().</p>
<p><b>is_ok</b> is <b>false</b> if there was no previous call to mongoc_bulkwrite_execute() or if execution failed.</p>
<p><b>serverid</b> is the server ID last used in mongoc_bulkwrite_execute().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
