---
title: "mongoc_write_concern_is_default(3)"
name: "mongoc_write_concern_is_default"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_is_default/"
description: "mongoc_write_concern_is_default – Returns true if write_concern has not been modified from the default."
---

<pre><code>bool
mongoc_write_concern_is_default (mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A pointer to a mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if <b>write_concern</b> has not been modified from the default. For example, if no &quot;w&quot; option is set in the MongoDB URI and you have not called mongoc_client_set_write_concern(), then mongoc_write_concern_is_default() is true for the write concern returned by mongoc_client_get_write_concern().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
