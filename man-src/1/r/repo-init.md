---
title: "repo-init(1)"
name: "repo-init"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-init/"
description: "repo – repo init – manual page for repo init"
---

<p>repo – repo init - manual page for repo init</p> <h2>SYNOPSIS</h2>
<pre><code>repo init [options] [manifest url]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Initialize a repo client checkout in the current directory</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
</dl> <h3>Manifest options:</h3>
<dl> 
<dt><b>-u</b> URL, <b>--manifest-url</b>=<i>URL</i></dt> 
<dd>manifest repository location</dd> 
<dt><b>-b</b> REVISION, <b>--manifest-branch</b>=<i>REVISION</i></dt> 
<dd>manifest branch or revision (use HEAD for default)</dd> 
<dt><b>--manifest-upstream-branch</b>=<i>BRANCH</i></dt> 
<dd>when a commit is provided to <b>--manifest-branch</b>, this is the name of the git ref in which the commit can be found</dd> 
<dt><b>-m</b> NAME.xml, <b>--manifest-name</b>=<i>NAME</i>.xml</dt> 
<dd>initial manifest file</dd> 
<dt><b>-g</b> GROUP, <b>--groups</b>=<i>GROUP</i></dt> 
<dd>restrict manifest projects to ones with specified group(s) [default|all|G1,G2,G3|G4,-G5,-G6]</dd> 
<dt><b>-p</b> PLATFORM, <b>--platform</b>=<i>PLATFORM</i></dt> 
<dd>restrict manifest projects to ones with a specified platform group [auto|all|none|linux|darwin|...]</dd> 
<dt><b>--submodules</b></dt> 
<dd>sync any submodules associated with the manifest repo</dd> 
<dt><b>--standalone-manifest</b></dt> 
<dd>download the manifest as a static file rather then create a git checkout of the manifest repo</dd> 
<dt><b>--manifest-depth</b>=<i>DEPTH</i></dt> 
<dd>create a shallow clone of the manifest repo with given depth (0 for full clone); see git clone (default: 0)</dd>
</dl> <h3>Manifest (only) checkout options:</h3>
<dl> 
<dt><b>-c</b>, <b>--current-branch</b></dt> 
<dd>fetch only current manifest branch from server (default)</dd> 
<dt><b>--no-current-branch</b></dt> 
<dd>fetch all manifest branches from server</dd> 
<dt><b>--tags</b></dt> 
<dd>fetch tags in the manifest</dd> 
<dt><b>--no-tags</b></dt> 
<dd>don't fetch tags in the manifest</dd>
</dl> <h3>Checkout modes:</h3>
<dl> 
<dt><b>--mirror</b></dt> 
<dd>create a replica of the remote repositories rather than a client working directory</dd> 
<dt><b>--archive</b></dt> 
<dd>checkout an archive instead of a git repository for each project. See git archive.</dd> 
<dt><b>--worktree</b></dt> 
<dd>use git-worktree to manage projects</dd>
</dl> <h3>Project checkout optimizations:</h3>
<dl> 
<dt><b>--reference</b>=<i>DIR</i></dt> 
<dd>location of mirror directory</dd> 
<dt><b>--dissociate</b></dt> 
<dd>dissociate from reference mirrors after clone</dd> 
<dt><b>--depth</b>=<i>DEPTH</i></dt> 
<dd>create a shallow clone with given depth; see git clone</dd> 
<dt><b>--partial-clone</b></dt> 
<dd>perform partial clone (https://gitscm.com/docs/gitrepositorylayout#_code_partialclone_code)</dd> 
<dt><b>--no-partial-clone</b></dt> 
<dd>disable use of partial clone (https://gitscm.com/docs/gitrepositorylayout#_code_partialclone_code)</dd> 
<dt><b>--partial-clone-exclude</b>=<i>PARTIAL_CLONE_EXCLUDE</i></dt> 
<dd>exclude the specified projects (a comma-delimited project names) from partial clone (https://gitscm.com/docs/gitrepositorylayout#_code_partialclone_code)</dd> 
<dt><b>--clone-filter</b>=<i>CLONE_FILTER</i></dt> 
<dd>filter for use with <b>--partial-clone</b> [default: blob:none]</dd> 
<dt><b>--use-superproject</b></dt> 
<dd>use the manifest superproject to sync projects; implies <b>-c</b></dd> 
<dt><b>--no-use-superproject</b></dt> 
<dd>disable use of manifest superprojects</dd> 
<dt><b>--clone-bundle</b></dt> 
<dd>enable use of <i>/clone.bundle</i> on HTTP/HTTPS (default if not <b>--partial-clone</b>)</dd> 
<dt><b>--no-clone-bundle</b></dt> 
<dd>disable use of <i>/clone.bundle</i> on HTTP/HTTPS (default if <b>--partial-clone</b>)</dd> 
<dt><b>--git-lfs</b></dt> 
<dd>enable Git LFS support</dd> 
<dt><b>--no-git-lfs</b></dt> 
<dd>disable Git LFS support</dd>
</dl> <h3>repo Version options:</h3>
<dl> 
<dt><b>--repo-url</b>=<i>URL</i></dt> 
<dd>repo repository location ($REPO_URL)</dd> 
<dt><b>--repo-rev</b>=<i>REV</i></dt> 
<dd>repo branch or revision ($REPO_REV)</dd> 
<dt><b>--no-repo-verify</b></dt> 
<dd>do not verify repo source code</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>--config-name</b></dt> 
<dd>Always prompt for name/e-mail</dd>
</dl> <h3>Multi-manifest:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl>
<p>Run `repo help init` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo init' command is run once to install and initialize repo. The latest repo source code and manifest collection is downloaded from the server and is installed in the .repo/ directory in the current working directory.</p>
<p>When creating a new checkout, the manifest URL is the only required setting. It may be specified using the <b>--manifest-url</b> option, or as the first optional argument.</p>
<p>The optional <b>-b</b> argument can be used to select the manifest branch to checkout and use. If no branch is specified, the remote's default branch is used. This is equivalent to using <b>-b</b> HEAD.</p>
<p>The optional <b>--manifest-upstream-branch</b> argument can be used when a commit is provided to <b>--manifest-branch</b> (or <b>-b</b>), to specify the name of the git ref in which the commit can be found.</p>
<p>The optional <b>-m</b> argument can be used to specify an alternate manifest to be used. If no manifest is specified, the manifest default.xml will be used.</p>
<p>If the <b>--standalone-manifest</b> argument is set, the manifest will be downloaded directly from the specified <b>--manifest-url</b> as a static file (rather than setting up a manifest git checkout). With <b>--standalone-manifest</b>, the manifest will be fully static and will not be re-downloaded during subsesquent `repo init` and `repo sync` calls.</p>
<p>The <b>--reference</b> option can be used to point to a directory that has the content of a <b>--mirror</b> sync. This will make the working directory use as much data as possible from the local reference directory when fetching from the server. This will make the sync go a lot faster by reducing data traffic on the network.</p>
<p>The <b>--dissociate</b> option can be used to borrow the objects from the directory specified with the <b>--reference</b> option only to reduce network transfer, and stop borrowing from them after a first clone is made by making necessary local copies of borrowed objects.</p>
<p>The <b>--no-clone-bundle</b> option disables any attempt to use <i>$URL/clone.bundle</i> to bootstrap a new Git repository from a resumeable bundle file on a content delivery network. This may be necessary if there are problems with the local Python HTTP client or proxy configuration, but the Git binary works.</p>
<p>Switching Manifest Branches</p>
<p>To switch to another manifest branch, `repo init <b>-b</b> otherbranch` may be used in an existing client. However, as this only updates the manifest, a subsequent `repo sync` (or `repo sync <b>-d</b>`) is necessary to update the working directory files.</p>
