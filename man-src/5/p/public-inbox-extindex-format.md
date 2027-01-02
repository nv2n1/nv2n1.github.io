---
title: "public-inbox-extindex-format(5)"
name: "public-inbox-extindex-format"
section: "5"
letter: "p"
url: "/docs/linux/man/5-public-inbox-extindex-format/"
description: "public-inbox-extindex-format – external index format description"
---

<p>public-inbox-extindex-format – external index format description</p> <h2>DESCRIPTION</h2>
<p>The extindex is an index-only evolution of the per-inbox SQLite and Xapian indices used by <b>public-inbox-v2-format</b>(5) and <b>public-inbox-v1-format</b>(5). It exists to facilitate searches across multiple inboxes as well as to reduce index space when messages are cross-posted to several existing inboxes.</p>
<p>It transparently indexes messages across any combination of v1 and v2 inboxes and data about inboxes themselves.</p> <h2>DIRECTORY LAYOUT</h2>
<p>While inspired by v2, there is no git blob storage nor &quot;msgmap.sqlite3&quot; DB.</p>
<p>Instead, there is an &quot;ALL.git&quot; (all caps) git repo which treats every indexed v1 inbox or v2 epoch as a git alternate.</p>
<p>As with v2 inboxes, it uses &quot;over.sqlite3&quot; and Xapian &quot;shards&quot; for WWW and IMAP use. Several exclusive new tables are added to deal with &quot;XREF3 DEDUPLICATION&quot; and metadata.</p>
<p>Unlike v1 and v2 inboxes, it is NOT designed to map to a NNTP newsgroup. Thus it lacks &quot;msgmap.sqlite3&quot; to enforce the unique Message-ID requirement of NNTP.</p> <h3>INDEX OVERVIEW AND DEFINITIONS</h3>
<pre>  $SCHEMA_VERSION - DB schema version (for Xapian)
  $SHARD - Integer starting with 0 based on parallelism
  foo/                              # &quot;foo&quot; is the name of the index
  - ei.lock                         # lock file to protect global state
  - ALL.git                         # empty, alternates for inboxes
  - ei$SCHEMA_VERSION/$SHARD        # per-shard Xapian DB
  - ei$SCHEMA_VERSION/over.sqlite3  # overview DB for WWW, IMAP
  - ei$SCHEMA_VERSION/misc          # misc Xapian DB
</pre>
<p>File and directory names are intentionally different from analogous v2 names to ensure extindex and v2 inboxes can easily be distinguished from each other.</p> <h3>XREF3 DEDUPLICATION</h3>
<p>Due to cross-posted messages being the norm in the large Linux kernel development community and Xapian indices being the primary consumer of storage, it makes sense to deduplicate indexing as much as possible.</p>
<p>The internal storage format is based on the NNTP &quot;Xref&quot; tuple, but with the addition of a third element: the git blob OID. Thus the triple is expressed in string form as:</p>

<pre>        $NEWSGROUP_NAME:$ARTICLE_NUM:$OID
</pre>
<p>If no &quot;newsgroup&quot; is configured for an inbox, the &quot;inboxdir&quot; of the inbox is used.</p>
<p>This data is stored in the &quot;xref3&quot; table of over.sqlite3.</p> <h3>misc XAPIAN DB</h3>
<p>In addition to the numeric Xapian shards for indexing messages, there is a new, in-development Xapian index for storing data about inboxes themselves and other non-message data. This index allows us to speed up operations involving hundreds or thousands of inboxes.</p> <h2>BENEFITS</h2>
<p>In addition to providing cross-inbox search capabilities, it can also replace per-inbox Xapian shards (but not per-inbox over.sqlite3). This allows reduction in disk space, open file handles, and associated memory use.</p> <h2>CAVEATS</h2>
<p>Relocating v1 and v2 inboxes on the filesystem will require extindex to be garbage-collected and/or reindexed.</p>
<p>Configuring and maintaining stable &quot;newsgroup&quot; names before any messages are indexed from every inbox can avoid expensive reindexing and rely exclusively on GC.</p> <h2>LOCKING</h2>
<p><b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locking exclusively locks the empty ei.lock file for all non-atomic operations.</p> <h2>THANKS</h2>
<p>Thanks to the Linux Foundation for sponsoring the development and testing.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-v2-format</b>(5)</p>
