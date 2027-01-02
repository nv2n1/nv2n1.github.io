---
title: "lei-store-format(5)"
name: "lei-store-format"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lei-store-format/"
description: "lei-store-format – lei/store format description"
---

<p>lei-store-format – lei/store format description</p> <h2>DESCRIPTION</h2>
<p>&quot;lei/store&quot; is a hybrid store based on <b>public-inbox-extindex-format</b>(5) (&quot;extindex&quot;) combined with <b>public-inbox-v2-format</b>(5) (&quot;v2&quot;) for blob storage. While v2 is ideal for archiving a single public mailing list; it was never intended for personal mail nor storing multiple blobs of the &quot;same&quot; message.</p>
<p>As with extindex, it can index disparate &quot;List-Id&quot; headers belonging to the &quot;same&quot; message with different git blob OIDs. Unlike v2 and extindex, &quot;Message-ID&quot; headers are NOT required; allowing unsent draft messages to be stored and indexed.</p> <h2>DIRECTORY LAYOUT</h2>
<p>Blob storage exists in the form of v2-style epochs. These epochs are under the &quot;local/&quot; directory (instead of &quot;git/&quot;) to prevent them from being accidentally treated as a v2 inbox.</p> <h3>INDEX OVERVIEW AND DEFINITIONS</h3>
<pre>  $EPOCH - Integer starting with 0 based on time
  $SCHEMA_VERSION - DB schema version (for Xapian)
  $SHARD - Integer starting with 0 based on parallelism
  ~/.local/share/lei/store
  - local/$EPOCH.git                # normal bare git repositories
  - mail_sync.sqlite3               # sync state IMAP, Maildir, NNTP
</pre>
<p>Additionally, the following share the same roles they do in extindex:</p>

<pre>  - ei.lock                         # lock file to protect global state
  - ALL.git                         # empty, alternates for local/*.git
  - ei$SCHEMA_VERSION/$SHARD        # per-shard Xapian DB
  - ei$SCHEMA_VERSION/over.sqlite3  # overview DB for WWW, IMAP
  - ei$SCHEMA_VERSION/misc          # misc Xapian DB
</pre> <h3>XREF3 DEDUPLICATION</h3>
<p>Index deduplication follows extindex, see &quot;XREF3 DEDUPLICATION&quot; in <b>public-inbox-extindex-format</b>(5) for more information.</p> <h3>BLOB DEDUPLICATION</h3>
<p>The contents of &quot;local/*.git&quot; repos is deduplicated by git blob object IDs (currently SHA-1). This allows multiple copies of cross-posted and personally Cc-ed messages to be stored with different &quot;Received:&quot;, &quot;X-Spam-Status:&quot; and similar headers to allow troubleshooting.</p> <h3>VOLATILE METADATA</h3>
<p>Keywords and label information (as described in RFC 8621 for JMAP) is stored in existing Xapian shards (&quot;ei$SCHEMA_VERSION/$SHARD&quot;). It is possible to search for messages matching labels and keywords using &quot;L:&quot; and &quot;kw:&quot;, respectively. As with all data stored in Xapian indices, volatile metadata is associated with the Xapian document, thus it is shared across different blobs of the &quot;same&quot; message.</p> <h3>mail_sync.sqlite3</h3>
<p>This SQLite database maintained for bidirectional mapping of git blobs to IMAP UIDs, Maildir file names, and NNTP article numbers.</p>
<p>It is also used for retrieving messages from Maildirs indexed by <b>lei-index</b>(1).</p> <h2>IPC</h2>
<p><b>lei-daemon</b>(8) communicates with the &quot;lei/store&quot; process using <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) &quot;SOCK_SEQPACKET&quot; sockets.</p> <h2>CAVEATS</h2>
<p>Reindexing and synchronization is not yet supported.</p> <h2>THANKS</h2>
<p>Thanks to the Linux Foundation for sponsoring the development and testing.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-v2-format</b>(5), <b>public-inbox-extindex</b>(5)</p>
