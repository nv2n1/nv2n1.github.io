---
title: "public-inbox-v2-format(5)"
name: "public-inbox-v2-format"
section: "5"
letter: "p"
url: "/docs/linux/man/5-public-inbox-v2-format/"
description: "public-inbox-v2-format – structure of public inbox v2 archives"
---

<p>public-inbox-v2-format – structure of public inbox v2 archives</p> <h2>DESCRIPTION</h2>
<p>The v2 format is designed primarily to address several scalability problems of the original format described at <b>public-inbox-v1-format</b>(5). It also handles messages with Message-IDs.</p> <h2>INBOX LAYOUT</h2>
<p>The key change in v2 is the inbox is no longer a bare git repository, but a directory with two or more git repositories. v2 divides git repositories by time &quot;epochs&quot; and Xapian databases for parallelism by &quot;shards&quot;.</p> <h3>INBOX OVERVIEW AND DEFINITIONS</h3>
<pre>  $EPOCH - Integer starting with 0 based on time
  $SCHEMA_VERSION - DB schema version (for Xapian)
  $SHARD - Integer starting with 0 based on parallelism
  foo/                              # &quot;foo&quot; is the name of the inbox
  - inbox.lock                      # lock file to protect global state
  - git/$EPOCH.git                  # normal git repositories
  - all.git                         # empty, alternates to $EPOCH.git
  - xap$SCHEMA_VERSION/$SHARD       # per-shard Xapian DB
  - xap$SCHEMA_VERSION/over.sqlite3 # OVER-view DB for NNTP, threading
  - msgmap.sqlite3                  # same the v1 msgmap
</pre>
<p>For blob lookups, the reader only needs to open the &quot;all.git&quot; repository with $GIT_DIR/objects/info/alternates which references every $EPOCH.git repo.</p>
<p>Individual $EPOCH.git repos DO NOT use alternates themselves as git currently limits recursion of alternates nesting depth to 5.</p> <h3>GIT EPOCHS</h3>
<p>One of the inherent scalability problems with git itself is the full history of a project must be stored and carried around to all clients. To address this problem, the v2 format uses multiple git repositories, stored as time-based &quot;epochs&quot;.</p>
<p>We currently divide epochs into roughly one gigabyte segments; but this size can be configurable (if needed) in the future.</p>
<p>A pleasant side-effect of this design is the git packs of older epochs are stable, allowing them to be cloned without requiring expensive pack generation. This also allows clients to clone only the epochs they are interested in to save bandwidth and storage.</p>
<p>To minimize changes to existing v1-based code and simplify our code, we use the &quot;alternates&quot; mechanism described in <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5) to link all the epoch repositories with a single read-only &quot;all.git&quot; endpoint.</p>
<p>Processes retrieve blobs via the &quot;all.git&quot; repository, while writers write blobs directly to epochs.</p> <h3>GIT TREE LAYOUT</h3>
<p>One key problem specific to v1 was large trees were frequently a performance problem as name lookups are expensive and there were limited deltafication opportunities with unpredictable file names. As a result, all Xapian-enabled installations retrieve blob object_ids directly in v1, bypassing tree lookups.</p>
<p>While dividing git repositories into epochs caps the growth of trees, worst-case tree size was still unnecessary overhead and worth eliminating.</p>
<p>So in contrast to the big trees of v1, the v2 git tree contains only a single file at the top-level of the tree, either 'm' (for 'mail' or 'message') or 'd' (for deleted). A tree does not have 'm' and 'd' at the same time.</p>
<p>Mail is still stored in blobs (instead of inline with the commit object) as we still need a stable reference in the indices in case commit history is rewritten to comply with legal requirements.</p>
<p>After-the-fact invocations of public-inbox-index will ignore messages written to 'd' after they are written to 'm'.</p>
<p>Deltafication is not significantly improved over v1, but overall storage for trees is made as as small as possible. Initial statistics and benchmarks showing the benefits of this approach are documented at:</p>
<p>&lt;https://public-inbox.org/meta/20180209205140.GA11047@dcvr/&gt;</p> <h3>XAPIAN SHARDS</h3>
<p>Another second scalability problem in v1 was the inability to utilize multiple CPU cores for Xapian indexing. This is addressed by using shards in Xapian to perform import indexing in parallel.</p>
<p>As with git alternates, Xapian natively supports a read-only interface which transparently abstracts away the knowledge of multiple shards. This allows us to simplify our read-only code paths.</p>
<p>The performance of the storage device is now the bottleneck on larger multi-core systems. In our experience, performance is improved with high-quality and high-quantity solid-state storage. Issuing TRIM commands with <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8) was necessary to maintain consistent performance while developing this feature.</p>
<p>Rotational storage devices perform significantly worse than solid state storage for indexing of large mail archives; but are fine for backup and usable for small instances.</p>
<p>As of public-inbox 1.6.0, the &quot;publicInbox.indexSequentialShard&quot; option of <b>public-inbox-index</b>(1) may be used with a high shard count to ensure individual shards fit into page cache when the entire Xapian DB cannot.</p>
<p>Our use of the &quot;OVERVIEW DB&quot; requires Xapian document IDs to remain stable. Using <b>public-inbox-compact</b>(1) and <b>public-inbox-xcpdb</b>(1) wrappers are recommended over tools provided by Xapian.</p> <h3>OVERVIEW DB</h3>
<p>Towards the end of v2 development, it became apparent Xapian did not perform well for sorting large result sets used to generate the landing page in the PSGI UI (/$INBOX/) or many queries used by the NNTP server. Thus, SQLite was employed and the Xapian &quot;skeleton&quot; DB was renamed to the &quot;overview&quot; DB (after the NNTP OVER/XOVER commands).</p>
<p>The overview DB maintains all the header information necessary to implement the NNTP OVER/XOVER commands and non-search endpoints of the PSGI UI.</p>
<p>Xapian has become completely optional for v2 (as it is for v1), but SQLite remains required for v2. SQLite turns out to be powerful enough to maintain overview information. Most of the PSGI and all of the NNTP functionality is possible with only SQLite in addition to git.</p>
<p>The overview DB was an instrumental piece in maintaining near constant-time read performance on a dataset 2-3 times larger than LKML history as of 2018.</p>
<p><i>GHOST MESSAGES</i></p>
<p>The overview DB also includes references to &quot;ghost&quot; messages, or messages which have replies but have not been seen by us. Thus it is expected to have more rows than the &quot;msgmap&quot; DB described below.</p> <h3>msgmap.sqlite3</h3>
<p>The SQLite msgmap DB is unchanged from v1, but it is now at the top-level of the directory.</p> <h2>OBJECT IDENTIFIERS</h2>
<p>There are three distinct type of identifiers. content_hash is the new one for v2 and should make message removal and deduplication easier. object_id and Message-ID are already known.</p>
<dl> 
<dt>object_id</dt> 
<dd>The blob identifier git uses (currently SHA-1). No need to publicly expose this outside of normal git ops (cloning) and there's no need to make this searchable. As with v1 of public-inbox, this is stored as part of the Xapian document so expensive name lookups can be avoided for document retrieval.</dd> 
<dt>Message-ID</dt> 
<dd>The email header; duplicates allowed for archival purposes. This remains a searchable field in Xapian. Note: it's possible for emails to have multiple Message-ID headers (and <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) had that bug for a bit); so we take all of them into account. In case of conflicts detected by content_hash below, we generate a new Message-ID based on content_hash; if the generated Message-ID still conflicts, a random one is generated.</dd> 
<dt>content_hash</dt> 
<dd>A hash of relevant headers and raw body content for purging of unwanted content. This is not stored anywhere, but always calculated on-the-fly. <p>For now, the relevant headers are:</p>  <pre>        Subject, From, Date, References, In-Reply-To, To, Cc
    </pre> <p>Received, List-Id, and similar headers are NOT part of content_hash as they differ across lists and we will want removal to be able to cross lists.</p> <p>The textual parts of the body are decoded, CRLF normalized to LF, and trailing whitespace stripped. Notably, hashing the raw body risks being broken by list signatures; but we can use filters (e.g. PublicInbox::Filter::Vger) to clean the body for imports.</p> <p>content_hash is SHA-256 for now; but can be changed at any time without making DB changes.</p> </dd>
</dl> <h2>LOCKING</h2>
<p><b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locking exclusively locks the empty inbox.lock file for all non-atomic operations.</p> <h2>HEADERS</h2>
<p>Same handling as with v1, except the Message-ID header will be generated if not provided or conflicting. &quot;Bytes&quot;, &quot;Lines&quot; and &quot;Content-Length&quot; headers are stripped and not allowed, they can interfere with further processing.</p>
<p>The &quot;Status&quot; mbox header is also stripped as that header makes no sense in a public archive.</p> <h2>THANKS</h2>
<p>Thanks to the Linux Foundation for sponsoring the development and testing of the v2 format.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5), <b>public-inbox-v1-format</b>(5)</p>
