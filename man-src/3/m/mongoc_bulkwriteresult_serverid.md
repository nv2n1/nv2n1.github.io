---
title: "mongoc_bulkwriteresult_serverid(3)"
name: "mongoc_bulkwriteresult_serverid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteresult_serverid/"
description: "mongoc_bulkwriteresult_serverid – Returns the most recently selected server."
---

<pre><code>uint32_t
mongoc_bulkwriteresult_serverid (const mongoc_bulkwriteresult_t *self);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the most recently selected server. The returned value may differ from a <b>serverid</b> previously set with mongoc_bulkwriteopts_set_serverid() if a retry occurred. A server ID of 0 indicates that no server was successfully selected. Intended for use by wrapping drivers that select a server before running the operation.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
