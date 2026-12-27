---
title: "mongoc_client_session_get_dirty(3)"
name: "mongoc_client_session_get_dirty"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_dirty/"
description: "mongoc_client_session_get_dirty – This function is intended for use by drivers that wrap libmongoc."
---

<pre><code>bool
mongoc_client_session_get_dirty (const mongoc_client_session_t *session);</code></pre><p>Indicates whether session has been marked "dirty" as defined in the driver sessions specification &lt;https://github.com/mongodb/specifications/blob/master/source/sessions/driver-sessions.md&gt;.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A const mongoc_client_session_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function is intended for use by drivers that wrap libmongoc. It is not useful in client applications.</p> <h2>RETURNS</h2>
<p>A boolean indicating whether the session has been marked &quot;dirty&quot;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
