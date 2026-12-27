---
title: "mongoc_client_session_get_lsid(3)"
name: "mongoc_client_session_get_lsid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_lsid/"
description: "mongoc_client_session_get_lsid – Get the server-side \"logical session ID\" associated with this mongoc_client_session_t as a BSON document."
---

<pre><code>const bson_t *
mongoc_client_session_get_lsid (mongoc_client_session_t *session);</code></pre><p>Get the server-side "logical session ID" associated with this mongoc_client_session_t as a BSON document.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that is valid only for the lifetime of <b>session</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
