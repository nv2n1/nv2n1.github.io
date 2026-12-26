---
title: "mongoc_write_concern_set_journal(3)"
name: "mongoc_write_concern_set_journal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_set_journal/"
description: "mongoc_write_concern_set_journal – Sets if the write must have been journaled before indicating success."
---

<pre><code>void
mongoc_write_concern_set_journal (mongoc_write_concern_t *write_concern,
                                  bool journal);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>journal</b>: A boolean.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets if the write must have been journaled before indicating success.</p>
<p>Beginning in version 1.9.0, this function can now alter the write concern after it has been used in an operation. Previously, using the struct with an operation would mark it as &quot;frozen&quot; and calling this function would log a warning instead instead of altering the write concern.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
