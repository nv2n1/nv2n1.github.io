---
title: "gbp-pull(1)"
name: "gbp-pull"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-pull/"
description: "gbp-pull – Update a Git repository from a remote, aware of necessary packaging branch tracking"
---

<p>gbp-pull – Update a Git repository from a remote, aware of necessary packaging branch tracking</p> <h2>SYNOPSIS</h2>
<pre><code>gbp pull
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--force] [--all] [--redo-pq] [--[no-]pristine-tar] [--ignore-branch] [--debian-branch= branch_name] [--upstream-branch= branch_name] [--track-missing] [--depth= depth] [repository]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp pull</b> updates the <i>debian</i>, <i>upstream</i> and <i>pristine-tar</i> branches from remote repositories in one go. It checks if the update is safe (would result in a <i>fast-forward</i> merge) and aborts otherwise.</p>
<p>If given on the command line the changes are fetched from the given repository otherwise the default for <i>repository</i> is read from the <i>remote</i> configuration for each branch (in git's configuration).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--force</b></dt> 
<dd>Force a branch update even if this results in a non fast forward update.</dd>
</dl>
<p><b>Warning</b></p><p>Forcing a branch update makes you lose your modifications.</p> <dl> 
<dt><b>--all</b></dt> 
<dd>Update all remote-tracking branches that have identical name in the remote repository.</dd> 
<dt><b>--redo-pq</b></dt> 
<dd>Also rebuild the corresponding patch-queue using <b>gbp pq</b>.</dd>
</dl>
<p><b>Warning</b></p><p>This drops the patch-queue branch if it exists.</p> <dl> 
<dt><b>--ignore-branch</b></dt> 
<dd>Don't care if we're on a branch or in detached head state.</dd> 
<dt><b>--debian-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the Debian package is being developed on, default is <i>master</i>.</dd> 
<dt><b>--upstream-branch</b>=<i>branch_name</i></dt> 
<dd>The branch in the Git repository the upstream sources are put onto. Default is <i>upstream</i>.</dd> 
<dt><b>--track-missing</b></dt> 
<dd>If a branch is missing in the local repository try to fetch it from the remote side and (if it exists) fetch it and set up branch tracking for it. This ensures that branches that are added at a later point to the remote side (e.g. <i>pristine-tar</i>) are picked up automatically. Note that it's not an error for the branch to not exist on the remote side.</dd> 
<dt><b>--depth</b>=<i>depth</i></dt> 
<dd>Git history depth, for deepening shallow git clones.</dd> 
<dt><b>--pristine-tar</b></dt> 
<dd>Whether to update the pristine-tar branch too.</dd>
</dl> <h2>EXIT CODES</h2>
<p>When <b>gbp pull</b> finishes, it indicates success or failure with its exit code:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Success.</dd> 
<dt><b>1</b></dt> 
<dd>An error occurred during the pull, see the printed error message for details.</dd> 
<dt><b>2</b></dt> 
<dd>At least one branch couldn't be fast forwarded.</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-clone</b>(1), <b>gbp-pq</b>(1), <b>gbp.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
