---
title: "mongoc_read_prefs_set_hedge(3)"
name: "mongoc_read_prefs_set_hedge"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_set_hedge/"
description: "Deprecated since version MongoDB: Server 8.0"
---

<p>Deprecated since version MongoDB: Server 8.0</p>
<p>Hedged reads are deprecated in MongoDB version 8.0 and will be removed in a future release.</p>
 <h2>SYNOPSIS</h2>
<pre><code>void
mongoc_read_prefs_set_hedge (mongoc_read_prefs_t *read_prefs,
                             const bson_t *hedge);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li> <li><b>hedge</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the hedge document to be used for the read preference. Sharded clusters running MongoDB 4.4 or later can dispatch read operations in parallel, returning the result from the fastest host and cancelling the unfinished operations.</p>
<p>For example, this is a valid hedge document</p> 
<pre>{
   enabled: true
}
</pre>
<p>Appropriate values for the <b>enabled</b> key are <b>true</b> or <b>false</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
