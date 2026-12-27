---
title: "mongoc_write_concern_journal_is_set(3)"
name: "mongoc_write_concern_journal_is_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_journal_is_set/"
description: "mongoc_write_concern_journal_is_set – Test whether this write concern's \"journal\" option was explicitly set or uses the default setting."
---

<pre><code>bool
mongoc_write_concern_journal_is_set (
   const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Test whether this write concern's &quot;journal&quot; option was explicitly set or uses the default setting.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
