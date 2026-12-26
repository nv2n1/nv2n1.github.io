---
title: "mongoc_write_concern_get_journal(3)"
name: "mongoc_write_concern_get_journal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_get_journal/"
description: "mongoc_write_concern_get_journal – Fetches if the write should be journaled before indicating success."
---

<pre><code>bool
mongoc_write_concern_get_journal (const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches if the write should be journaled before indicating success.</p> <h2>RETURNS</h2>
<p>Returns true if the write should be journaled.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
