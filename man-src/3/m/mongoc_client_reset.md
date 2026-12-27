---
title: "mongoc_client_reset(3)"
name: "mongoc_client_reset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_reset/"
description: "mongoc_client_reset – Calling mongoc_client_reset() prevents resource cleanup in the child process from interfering with the parent process."
---

<pre><code>void
mongoc_client_reset (mongoc_client_t *client);</code></pre><p>Call this method in the child after forking to invalidate the mongoc_client_t.</p><h2>DESCRIPTION</h2>
<p>Calling mongoc_client_reset() prevents resource cleanup in the child process from interfering with the parent process.</p>
<p>This method causes the client to clear its session pool without sending endSessions. It also increments an internal generation counter on the given client. After this method is called, cursors from previous generations will not issue a killCursors command when they are destroyed. Client sessions from previous generations cannot be used and should be destroyed.</p>
<p><b>Warning:</b></p> <p>This method should only be called on single threaded clients. Calling mongoc_client_reset() on a multi threaded client is a no-op and will result in a warning.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client</b>: A mongoc_client_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
