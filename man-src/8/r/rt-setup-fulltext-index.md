---
title: "rt-setup-fulltext-index(8)"
name: "rt-setup-fulltext-index"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-setup-fulltext-index/"
description: "rt-setup-fulltext-index – Helps create indexes for full text search"
---

<p>rt-setup-fulltext-index – Helps create indexes for full text search</p> <h2>DESCRIPTION</h2>
<p>This script creates the appropriate tables, columns, functions, and / or views necessary for full-text searching for your database type. It will drop any existing indexes in the process.</p>
<p>Please read <i>docs/full_text_indexing.pod</i> for complete documentation on full-text indexing for your database type.</p>
<p>If you have a non-standard database administrator user or password, you may use the &quot;--dba&quot; and &quot;--dba-password&quot; parameters to set them explicitly:</p>

<pre>    rt-setup-fulltext-index --dba sysdba --dba-password 'secret'
</pre>
<p>To test what will happen without running any DDL, pass the &quot;--dry-run&quot; flag.</p>
<p>The Oracle index determines which content-types it will index at creation time. By default, textual message bodies and textual uploaded attachments (attachments with filenames) are indexed; to ignore textual attachments, pass the &quot;--no-attachments&quot; flag when the index is created.</p> <h2>AUTHOR</h2>
<p>Ruslan Zakirov &lt;ruz@bestpractical.com&gt;, Alex Vandiver &lt;alexmv@bestpractical.com&gt;</p>
