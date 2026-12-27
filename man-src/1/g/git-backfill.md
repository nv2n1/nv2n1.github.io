---
title: "git-backfill(1)"
name: "git-backfill"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-backfill/"
description: "git-backfill – Download missing objects in a partial clone"
---

<p>git-backfill – Download missing objects in a partial clone</p> <h2>SYNOPSIS</h2>
<pre><code>git backfill [--min-batch-size=&lt;n&gt;] [--[no-]sparse] [--[no-]include-edges] [&lt;revision-range&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Blobless partial clones are created using <b>git</b> <b>clone</b> <b>--filter=blob:none</b> and then configure the local repository such that the Git client avoids downloading blob objects unless they are required for a local operation. This initially means that the clone and later fetches download reachable commits and trees but no blobs. Later operations that change the <b>HEAD</b> pointer, such as <b>git</b> <b>checkout</b> or <b>git</b> <b>merge</b>, may need to download missing blobs in order to complete their operation.</p>
<p>In the worst cases, commands that compute blob diffs, such as <b>git</b> <b>blame</b>, become very slow as they download the missing blobs in single-blob requests to satisfy the missing object as the Git command needs it. This leads to multiple download requests and no ability for the Git server to provide delta compression across those objects.</p>
<p>The <b>git</b> <b>backfill</b> command provides a way for the user to request that Git downloads the missing blobs (with optional filters) such that the missing blobs representing historical versions of files can be downloaded in batches. The <b>backfill</b> command attempts to optimize the request by grouping blobs that appear at the same path, hopefully leading to good delta compression in the packfile sent by the server.</p>
<p>In this way, <b>git</b> <b>backfill</b> provides a mechanism to break a large clone into smaller chunks. Starting with a blobless partial clone with <b>git</b> <b>clone</b> <b>--filter=blob:none</b> and then running <b>git</b> <b>backfill</b> in the local repository provides a way to download all reachable objects in several smaller network calls than downloading the entire repository at clone time.</p>
<p>By default, <b>git</b> <b>backfill</b> downloads all blobs reachable from the <b>HEAD</b> commit. This set can be restricted or expanded using various options below.</p>
<p>THIS COMMAND IS EXPERIMENTAL. ITS BEHAVIOR MAY CHANGE IN THE FUTURE.</p> <h2>OPTIONS</h2>
<p><b>--min-batch-size=</b><i>&lt;n&gt;</i></p>
<p>Specify a minimum size for a batch of missing objects to request from the server. This size may be exceeded by the last set of blobs seen at a given path. The default minimum batch size is 50,000.</p>
<p><b>--sparse</b>, <b>--no-sparse</b></p>
<p>Only download objects if they appear at a path that matches the current sparse-checkout. If the sparse-checkout feature is enabled, then <b>--sparse</b> is assumed and can be disabled with <b>--no-sparse</b>.</p>
<p><b>--include-edges</b>, <b>--no-include-edges</b></p>
<p>Include blobs from boundary commits in the backfill. Useful in preparation for commands like <b>git</b> <b>log</b> <b>-p</b> <b>A</b><b>..</b><b>B</b> or <b>git</b> <b>replay</b> <b>--onto</b> <b>TARGET</b> <b>A</b><b>..</b><b>B</b>, where A..B normally excludes A but you need the blobs from A as well. <b>--include-edges</b> is the default.</p>
<p><i>&lt;revision-range&gt;</i></p>
<p>Backfill only blobs reachable from commits in the specified revision range. When no <i>&lt;revision-range&gt;</i> is specified, it defaults to <b>HEAD</b> (i.e. the whole history leading to the current commit). For a complete list of ways to spell <i>&lt;revision-range&gt;</i>, see the &quot;Specifying Ranges&quot; section of <b><a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a></b>(7).</p><p>You may also use commit-limiting options understood by <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) such as <b>--first-parent</b>, <b>--since</b>, or pathspecs.</p>
<p>Most <b>--filter=</b><i>&lt;spec&gt;</i> options don’t work with the purpose of <b>git</b> <b>backfill</b>, but the <b>sparse:</b><i>&lt;oid&gt;</i> filter is integrated to provide a focused set of paths to download, distinct from the <b>--sparse</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1), <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
