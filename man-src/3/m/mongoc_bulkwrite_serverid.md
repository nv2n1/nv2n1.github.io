---
title: "mongoc_bulkwrite_serverid(3)"
name: "mongoc_bulkwrite_serverid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwrite_serverid/"
description: "mongoc_bulkwrite_serverid – Gets the server ID last used in the previous call to mongoc_bulkwrite_execute()."
---

<pre><code>mongoc_bulkwrite_serverid_t
mongoc_bulkwrite_serverid (const mongoc_bulkwrite_t * self, bson_error_t * error);</code></pre><h2>DESCRIPTION</h2>
<p>Gets the server ID last used in the previous call to mongoc_bulkwrite_execute(). If an error occurred, the <b>is_ok</b> member of mongoc_bulkwrite_serverid_t will be <b>false</b> and <b>error</b> will be set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
