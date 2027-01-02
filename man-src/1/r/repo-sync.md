---
title: "repo-sync(1)"
name: "repo-sync"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-sync/"
description: "repo – repo sync – manual page for repo sync"
---

<p>repo – repo sync - manual page for repo sync</p> <h2>SYNOPSIS</h2>
<pre><code>repo sync [&lt;project&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Update working tree to the latest revision</p> <h2>OPTIONS</h2>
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
<dt><b>-s</b>, <b>--smart-sync</b></dt> 
<dd>smart sync using manifest from the latest known good build</dd> 
<dt><b>-t</b> SMART_TAG, <b>--smart-tag</b>=<i>SMART_TAG</i></dt> 
<dd>smart sync using manifest from a known tag</dd>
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
<p>Run `repo help sync` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo sync' command synchronizes local project directories with the remote repositories specified in the manifest. If a local project does not yet exist, it will clone a new local directory from the remote repository and set up tracking branches as specified in the manifest. If the local project already exists, 'repo sync' will update the remote branches and rebase any new local changes on top of the new remote changes.</p>
<p>'repo sync' will synchronize all projects listed at the command line. Projects can be specified either by name, or by a relative or absolute path to the project's local directory. If no projects are specified, 'repo sync' will synchronize all projects listed in the manifest.</p>
<p>The <b>-d</b>/--detach option can be used to switch specified projects back to the manifest revision. This option is especially helpful if the project is currently on a topic branch, but the manifest revision is temporarily needed.</p>
<p>The <b>-s</b>/--smart-sync option can be used to sync to a known good build as specified by the manifest-server element in the current manifest. The <b>-t</b>/--smart-tag option is similar and allows you to specify a custom tag/label.</p>
<p>The <b>-u</b>/--manifest-server-username and <b>-p</b>/--manifest-server-password options can be used to specify a username and password to authenticate with the manifest server when using the <b>-s</b> or <b>-t</b> option.</p>
<p>If <b>-u</b> and <b>-p</b> are not specified when using the <b>-s</b> or <b>-t</b> option, 'repo sync' will attempt to read authentication credentials for the manifest server from the user's .netrc file.</p>
<p>'repo sync' will not use authentication credentials from <b>-u</b>/-p or .netrc if the manifest server specified in the manifest file already includes credentials.</p>
<p>By default, all projects will be synced. The <b>--fail-fast</b> option can be used to halt syncing as soon as possible when the first project fails to sync.</p>
<p>The <b>--force-sync</b> option can be used to overwrite existing git directories if they have previously been linked to a different object directory. WARNING: This may cause data to be lost since refs may be removed when overwriting.</p>
<p>The <b>--force-checkout</b> option can be used to force git to switch revs even if the index or the working tree differs from HEAD, and if there are untracked files. WARNING: This may cause data to be lost since uncommitted changes may be removed.</p>
<p>The <b>--force-remove-dirty</b> option can be used to remove previously used projects with uncommitted changes. WARNING: This may cause data to be lost since uncommitted changes may be removed with projects that no longer exist in the manifest.</p>
<p>The <b>--no-clone-bundle</b> option disables any attempt to use <i>$URL/clone.bundle</i> to bootstrap a new Git repository from a resumeable bundle file on a content delivery network. This may be necessary if there are problems with the local Python HTTP client or proxy configuration, but the Git binary works.</p>
<p>The <b>--fetch-submodules</b> option enables fetching Git submodules of a project from server.</p>
<p>The <b>-c</b>/--current-branch option can be used to only fetch objects that are on the branch specified by a project's revision.</p>
<p>The <b>--optimized-fetch</b> option can be used to only fetch projects that are fixed to a sha1 revision if the sha1 revision does not already exist locally.</p>
<p>The <b>--prune</b> option can be used to remove any refs that no longer exist on the remote.</p>
<p>The <b>--auto-gc</b> option can be used to trigger garbage collection on all projects. By default, repo does not run garbage collection.</p>
<p>SSH Connections</p>
<p>If at least one project remote URL uses an SSH connection (ssh://, git+ssh://, or user@host:path syntax) repo will automatically enable the SSH ControlMaster option when connecting to that host. This feature permits other projects in the same 'repo sync' session to reuse the same SSH tunnel, saving connection setup overheads.</p>
<p>To disable this behavior on UNIX platforms, set the GIT_SSH environment variable to 'ssh'. For example:</p>
<dl> 
 
<dd>export GIT_SSH=ssh repo sync</dd>
</dl>
<p>Compatibility</p>
<p>This feature is automatically disabled on Windows, due to the lack of UNIX domain socket support.</p>
<p>This feature is not compatible with url.insteadof rewrites in the user's ~/.gitconfig. 'repo sync' is currently not able to perform the rewrite early enough to establish the ControlMaster tunnel.</p>
<p>If the remote SSH daemon is Gerrit Code Review, version 2.0.10 or later is required to fix a server side protocol bug.</p>
