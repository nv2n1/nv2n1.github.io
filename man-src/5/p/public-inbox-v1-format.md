---
title: "public-inbox-v1-format(5)"
name: "public-inbox-v1-format"
section: "5"
letter: "p"
url: "/docs/linux/man/5-public-inbox-v1-format/"
description: "public-inbox-v1-format – git repository and tree description (aka \"ssoma\")"
---

<p>public-inbox-v1-format – git repository and tree description (aka &quot;ssoma&quot;)</p> <h2>DESCRIPTION</h2>
<p>WARNING: this does NOT describe the scalable v2 format used by public-inbox. Use of ssoma is not recommended for new installations due to scalability problems.</p>
<p>ssoma uses a git repository to store each email as a git blob. The tree filename of the blob is based on the SHA1 hexdigest of the first Message-ID header. A commit is made for each message delivered. The commit SHA-1 identifier is used by ssoma clients to track synchronization state.</p> <h2>PATHNAMES IN TREES</h2>
<p>A Message-ID may be extremely long and also contain slashes, so using them as a path name is challenging. Instead we use the SHA-1 hexdigest of the Message-ID (excluding the leading &quot;&lt;&quot; and trailing &quot;&gt;&quot;) to generate a path name. Leading and trailing white space in the Message-ID header is ignored for hashing.</p>
<p>A message with Message-ID of: &lt;20131106023245.GA20224@dcvr.yhbt.net&gt;</p>
<p>Would be stored as: f2/8c6cfd2b0a65f994c3e1be266105413b3d3f63</p>
<p>Thus it is easy to look up the contents of a message matching a given a Message-ID.</p> <h2>MESSAGE-ID CONFLICTS</h2>
<p>public-inbox v1 repositories currently do not resolve conflicting Message-IDs or messages with multiple Message-IDs.</p> <h2>HEADERS</h2>
<p>The Message-ID header is required. &quot;Bytes&quot;, &quot;Lines&quot; and &quot;Content-Length&quot; headers are stripped and not allowed, they can interfere with further processing. When using ssoma with public-inbox-mda, the &quot;Status&quot; mbox header is also stripped as that header makes no sense in a public archive.</p> <h2>LOCKING</h2>
<p><b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locking exclusively locks the empty $GIT_DIR/ssoma.lock file for all non-atomic operations.</p> <h2>EXAMPLE INPUT FLOW (SERVER-SIDE MDA)</h2>
<p>1. Message is delivered to a mail transport agent (MTA)</p>
<p>1a. (optional) reject/discard spam, this should run before ssoma-mda</p>
<p>1b. (optional) reject/strip unwanted attachments</p>
<p>ssoma-mda handles all steps once invoked.</p>
<p>2. Mail transport agent invokes ssoma-mda</p>
<p>3. reads message via stdin, extracting Message-ID</p>
<p>4. acquires exclusive flock lock on $GIT_DIR/ssoma.lock</p>
<p>5. creates or updates the blob of associated 2/38 SHA-1 path</p>
<p>6. updates the index and commits</p>
<p>7. releases $GIT_DIR/ssoma.lock</p>
<p>ssoma-mda can also be used as an <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) trigger to monitor maildirs, and the ability to monitor IMAP mailboxes using IDLE will be available in the future.</p> <h2>GIT REPOSITORIES (SERVERS)</h2>
<p>ssoma uses bare git repositories on both servers and clients.</p>
<p>Using the <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1) command with --bare is the recommend method of creating a git repository on a server:</p>

<pre>        git init --bare /path/to/wherever/you/want.git
</pre>
<p>There are no standardized paths for servers, administrators make all the choices regarding git repository locations.</p>
<p>Special files in $GIT_DIR on the server:</p>
<dl> 
<dt>$GIT_DIR/ssoma.lock</dt> 
<dd>An empty file for <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) locking. This is necessary to ensure the index and commits are updated consistently and multiple processes running MDA do not step on each other.</dd> 
<dt>$GIT_DIR/public-inbox/msgmap.sqlite3</dt> 
<dd>SQLite3 database maintaining a stable mapping of Message-IDs to NNTP article numbers. Used by <b>public-inbox-nntpd</b>(1) and created and updated by <b>public-inbox-index</b>(1). <p>Users of the PublicInbox::WWW interface will find it useful for attempting recovery from copy-paste truncations of URLs containing long Message-IDs.</p> <p>Automatically updated by <b>public-inbox-mda</b>(1), <b>public-inbox-learn</b>(1) and <b>public-inbox-watch</b>(1).</p> <p>Losing or damaging this file will cause synchronization problems for NNTP clients. This file is expected to be stable and require no updates to its schema.</p> <p>Requires DBD::SQLite.</p> </dd> 
<dt>$GIT_DIR/public-inbox/xapian$N/</dt> 
<dd>Xapian database for search indices in the PSGI web UI. <p>$N is the value of PublicInbox::Search::SCHEMA_VERSION, and installations may have parallel versions on disk during upgrades or to roll-back upgrades.</p> <p>This is created and updated by <b>public-inbox-index</b>(1).</p> <p>Automatically updated by <b>public-inbox-mda</b>(1), <b>public-inbox-learn</b>(1) and <b>public-inbox-watch</b>(1).</p> <p>This directory can always be regenerated with <b>public-inbox-index</b>(1). If lost or damaged, there is no need to back it up unless the CPU/memory cost of regenerating it outweighs the storage/transfer cost.</p> <p>Since SCHEMA_VERSION 15 and the development of the v2 format, the &quot;overview&quot; DB also exists in the xapian directory for v1 repositories. See &quot;OVERVIEW DB&quot; in <b>public-inbox-v2-format</b>(5)</p> <p>Our use of the &quot;OVERVIEW DB&quot; requires Xapian document IDs to remain stable. Using <b>public-inbox-compact</b>(1) and <b>public-inbox-xcpdb</b>(1) wrappers are recommended over tools provided by Xapian.</p> <p>This directory is large, often two to three times the size of the objects stored in a packed git repository.</p> </dd> 
<dt>$GIT_DIR/ssoma.index</dt> 
<dd>This file is no longer used or created by public-inbox, but it is updated if it exists to remain compatible with ssoma installations. <p>A git index file used for MDA updates. The normal git index (in $GIT_DIR/index) is not used at all as there is typically no working tree.</p> </dd>
</dl>
<p>Each client $GIT_DIR may have multiple mbox/maildir/command targets. It is possible for a client to extract the mail stored in the git repository to multiple mboxes for compatibility with a variety of different tools.</p> <h2>CAVEATS</h2>
<p>It is NOT recommended to check out the working directory of a git. there may be many files.</p>
<p>It is impossible to completely expunge messages, even spam, as git retains full history. Projects may (with adequate notice) cycle to new repositories/branches with history cleaned up via <b>git-filter-repo</b>(1) or <b><a href="/docs/linux/man/1-git-filter-branch/">git-filter-branch</a></b>(1). This is up to the administrators.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2013-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5), <b>ssoma</b>(1)</p>
