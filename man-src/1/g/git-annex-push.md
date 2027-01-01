---
title: "git-annex-push(1)"
name: "git-annex-push"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-push/"
description: "git-annex-push – push content to remotes"
---

<p>git-annex-push – push content to remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex push [remote ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command pushes content to remotes. It uploads both git repository content, and the content of annexed files.</p>
<p>You can use <b>git push</b> and <b>git-annex copy</b> by hand to do the same thing as this command, but this command handles several details, including making sure that the git-annex branch is pushed to the remote.</p>
<p>When using git-annex, often remotes are not bare repositories, because it's helpful to add remotes for nearby machines that you want to access the same annexed content. Pushing to a non-bare remote will not normally update the remote's current branch with changes from the local repository. (Unless the remote is configured with receive.denyCurrentBranch=updateInstead.)</p>
<p>To make working with such non-bare remotes easier, this command pushes not only local <b>master</b> to remote <b>master</b>, but also to remote <b>synced/master</b> (and similar with other branches). When <b>git-annex pull</b> (or git-annex sync<b>) is later run on the remote, it will merge the </b>synced/ branches that were pushed to it.</p>
<p>Some special remotes allow exporting a tree of files to them (<b>exporttree=yes</b>), and this command can be used to push to those remotes as well as regular git remotes. See git-annex-export(1) for details about how those special remotes work. In order for this command to export to a special remote, <b>remote.&lt;name&gt;.annex-tracking-branch</b> also must be configured, and have the same value as the currently checked out branch.</p>
<p>When git-annex-adjust(1) has been used to check out an adjusted branch, this command will propagate changes that have been made back to the parent branch, without propagating the adjustments.</p>
<p>Normally this tries to upload the content of each annexed file that is in the working tree, to any remote that it's pushing to that does not have a copy. To control which files are uploaded to a remote, configure the preferred content of the remote. When a file is not the preferred content of a remote, or of the local repository, this command will try to drop the file's content. See git-annex-preferred-content(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[remote]</b></dt> 
 
 
<dd>By default, this command pushes to all available remotes, except for remotes that have <b>remote.&lt;name&gt;.annex-push</b> (or <b>remote.&lt;name&gt;.annex-sync</b>) set to false or <b>remote.&lt;name&gt;.annex-readonly</b> set to true.</dd> 
 
<dd>By specifying the names of remotes (or remote groups), you can control which ones to push to.</dd> 
<dt><b>--fast</b></dt> 
<dd>Only push to the remotes with the lowest annex-cost value configured.</dd> 
 
<dd>When a list of remotes (or remote groups) is provided, it picks from amoung those, otherwise it picks from amoung all remotes.</dd> 
<dt><b>--only-annex</b> <b>-a</b>, <b>--not-only-annex</b></dt> 
<dd>Only push the git-annex branch and annexed content to remotes, not other git branches.</dd> 
 
<dd>The <b>annex.synconlyannex</b> configuration can be set to true to make this be the default behavior. To override such a setting, use <b>--not-only-annex</b>.</dd> 
 
<dd>When this is combined with --no-content, only the git-annex branch will be pushed.</dd> 
<dt><b>--no-content</b>, <b>-g</b>, <b>--content</b></dt> 
<dd>Use <b>--no-content</b> or <b>-g</b> to avoid uploading (and dropping) the content of annexed files.</dd> 
 
<dd>If you often use <b>--no-content</b>, you can set the <b>annex.synccontent</b> configuration to false to prevent uploading content by default. The <b>--content</b> option overrides that configuration.</dd> 
<dt><b>--content-of=path</b> <b>-C path</b></dt> 
<dd>Only upload (or drop) annexed files in the given path.</dd> 
 
<dd>This option can be repeated multiple times with different paths.</dd> 
 
<dd>Note that this option does not prevent exporting other files to an &quot;exporttree=yes&quot; remote.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Usually this command operates on annexed files in the current branch. This option makes it operate on all available versions of all annexed files (when preferred content settings allow).</dd> 
 
<dd>Note that preferred content settings that use <b>include=</b> or <b>exclude=</b> will only match the version of files currently in the work tree, but not past versions of files.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel pushing with up to the specified number of jobs running at once. For example: <b>-J10</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--cleanup</b></dt> 
<dd>Removes the local and remote <b>synced/</b> branches, which were created and pushed by <b>git-annex push</b> or <b>git-annex sync</b>. This option prevents all other activities.</dd> 
 
<dd>This can come in handy when you've pushed a change to remotes and now want to reset your master branch back before that change. So you run <b>git reset</b> and force-push the master branch to remotes, only to find that the next <b>git annex merge</b> or <b>git annex pull</b> brings the changes back. Why? Because the <b>synced/master</b> branch is hanging around and still has the change in it. Cleaning up the <b>synced/</b> branches prevents that problem.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-pull(1)</p>
<p>git-annex-sync(1)</p>
<p>git-annex-preferred-content(1)</p>
<p>git-annex-satisfy(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
