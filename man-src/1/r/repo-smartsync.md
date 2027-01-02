---
title: "repo-smartsync(1)"
name: "repo-smartsync"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-smartsync/"
description: "repo – repo smartsync – manual page for repo smartsync"
---

<p>repo – repo smartsync - manual page for repo smartsync</p> <h2>SYNOPSIS</h2>
<pre><code>repo smartsync [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Update working tree to the latest known good revision</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd> 
<dt><b>--jobs-network</b>=<i>JOBS</i></dt> 
<dd>number of network jobs to run in parallel (defaults to <b>--jobs</b> or 1). Ignored unless <b>--no-interleaved</b> is set</dd> 
<dt><b>--jobs-checkout</b>=<i>JOBS</i></dt> 
<dd>number of local checkout jobs to run in parallel (defaults to <b>--jobs</b> or 4). Ignored unless <b>--nointerleaved</b> is set</dd> 
<dt><b>-f</b>, <b>--force-broken</b></dt> 
<dd>obsolete option (to be deleted in the future)</dd> 
<dt><b>--fail-fast</b></dt> 
<dd>stop syncing after first error is hit</dd> 
<dt><b>--force-sync</b></dt> 
<dd>overwrite an existing git directory if it needs to point to a different object directory. WARNING: this may cause loss of data</dd> 
<dt><b>--force-checkout</b></dt> 
<dd>force checkout even if it results in throwing away uncommitted modifications. WARNING: this may cause loss of data</dd> 
<dt><b>--force-remove-dirty</b></dt> 
<dd>force remove projects with uncommitted modifications if projects no longer exist in the manifest. WARNING: this may cause loss of data</dd> 
<dt><b>--rebase</b></dt> 
<dd>rebase local commits regardless of whether they are published</dd> 
<dt><b>-l</b>, <b>--local-only</b></dt> 
<dd>only update working tree, don't fetch</dd> 
<dt><b>--no-manifest-update</b>, <b>--nmu</b></dt> 
<dd>use the existing manifest checkout as-is. (do not update to the latest revision)</dd> 
<dt><b>--interleaved</b></dt> 
<dd>fetch and checkout projects in parallel (default)</dd> 
<dt><b>--no-interleaved</b></dt> 
<dd>fetch and checkout projects in phases</dd> 
<dt><b>-n</b>, <b>--network-only</b></dt> 
<dd>fetch only, don't update working tree</dd> 
<dt><b>-d</b>, <b>--detach</b></dt> 
<dd>detach projects back to manifest revision</dd> 
<dt><b>-c</b>, <b>--current-branch</b></dt> 
<dd>fetch only current branch from server</dd> 
<dt><b>--no-current-branch</b></dt> 
<dd>fetch all branches from server</dd> 
<dt><b>-m</b> NAME.xml, <b>--manifest-name</b>=<i>NAME</i>.xml</dt> 
<dd>temporary manifest to use for this sync</dd> 
<dt><b>--clone-bundle</b></dt> 
<dd>enable use of <i>/clone.bundle</i> on HTTP/HTTPS</dd> 
<dt><b>--no-clone-bundle</b></dt> 
<dd>disable use of <i>/clone.bundle</i> on HTTP/HTTPS</dd> 
<dt><b>-u</b> MANIFEST_SERVER_USERNAME, <b>--manifest-server-username</b>=<i>MANIFEST_SERVER_USERNAME</i></dt> 
<dd>username to authenticate with the manifest server</dd> 
<dt><b>-p</b> MANIFEST_SERVER_PASSWORD, <b>--manifest-server-password</b>=<i>MANIFEST_SERVER_PASSWORD</i></dt> 
<dd>password to authenticate with the manifest server</dd> 
<dt><b>--fetch-submodules</b></dt> 
<dd>fetch submodules from server</dd> 
<dt><b>--use-superproject</b></dt> 
<dd>use the manifest superproject to sync projects; implies <b>-c</b></dd> 
<dt><b>--no-use-superproject</b></dt> 
<dd>disable use of manifest superprojects</dd> 
<dt><b>--tags</b></dt> 
<dd>fetch tags</dd> 
<dt><b>--no-tags</b></dt> 
<dd>don't fetch tags (default)</dd> 
<dt><b>--optimized-fetch</b></dt> 
<dd>only fetch projects fixed to sha1 if revision does not exist locally</dd> 
<dt><b>--retry-fetches</b>=<i>RETRY_FETCHES</i></dt> 
<dd>number of times to retry fetches on transient errors</dd> 
<dt><b>--prune</b></dt> 
<dd>delete refs that no longer exist on the remote (default)</dd> 
<dt><b>--no-prune</b></dt> 
<dd>do not delete refs that no longer exist on the remote</dd> 
<dt><b>--auto-gc</b></dt> 
<dd>run garbage collection on all synced projects</dd> 
<dt><b>--no-auto-gc</b></dt> 
<dd>do not run garbage collection on any projects (default)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
</dl> <h3>Multi-manifest options:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl> <h3>repo Version options:</h3>
<dl> 
<dt><b>--no-repo-verify</b></dt> 
<dd>do not verify repo source code</dd>
</dl> <h3>post-sync hooks:</h3>
<dl> 
<dt><b>--no-verify</b></dt> 
<dd>Do not run the post-sync hook.</dd> 
<dt><b>--verify</b></dt> 
<dd>Run the post-sync hook without prompting.</dd> 
<dt><b>--ignore-hooks</b></dt> 
<dd>Do not abort if post-sync hooks fail.</dd>
</dl>
<p>Run `repo help smartsync` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo smartsync' command is a shortcut for sync <b>-s</b>.</p>
