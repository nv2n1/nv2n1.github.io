---
title: "git-annex-pull(1)"
name: "git-annex-pull"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-pull/"
description: "git-annex-pull – pull content from remotes"
---

<p>git-annex-pull – pull content from remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex pull [remote ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command pulls content from remotes. It downloads both git repository content, and the content of annexed files. Like <b>git pull</b>, it merges changes into the current branch.</p>
<p>You can use <b>git pull</b> and <b>git-annex get</b> by hand to do the same thing as this command, but this command handles several details, including making sure that the git-annex branch is fetched from the remote.</p>
<p>Some special remotes contain a tree of files that can be imported, and this command can be used to pull from those remotes as well as regular git remotes. See git-annex-import(1) for details about how those special remotes work. In order for this command to import from a special remote, <b>remote.&lt;name&gt;.annex-tracking-branch</b> also must be configured, and have the same value as the currently checked out branch.</p>
<p>When git-annex-adjust(1) has been used to check out an adjusted branch, this command will also pull changes from the parent branch.</p>
<p>When git-annex-view(1) has been used to check out a view branch, this command will update the view branch to reflect any changes to the parent branch or metadata.</p>
<p>When git-annex-migrate(1) has been used in other repositories, this updates the content in the local repository for those migrations as well.</p>
<p>Normally this tries to download the content of each annexed file, from any remote that it's pulling from that has a copy. To control which files it downloads, configure the preferred content of the local repository. It will also drop files from a remote that are not preferred content of the remote. See git-annex-preferred-content(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[remote]</b></dt> 
 
 
<dd>By default this command pulls from all available remotes, except for remotes that have <b>remote.&lt;name&gt;.annex-pull</b> (or <b>remote.&lt;name&gt;.annex-sync</b>) set to false.</dd> 
 
<dd>By specifying the names of remotes (or remote groups), you can control which ones to pull from.</dd> 
<dt><b>--fast</b></dt> 
<dd>Only pull with the remotes with the lowest annex-cost value configured.</dd> 
 
<dd>When a list of remotes (or remote groups) is provided, it picks from among those, otherwise it picks from among all remotes.</dd> 
<dt><b>--only-annex</b> <b>-a</b>, <b>--not-only-annex</b></dt> 
<dd>Only pull the git-annex branch and annexed content from remotes, not other git branches.</dd> 
 
<dd>The <b>annex.synconlyannex</b> configuration can be set to true to make this be the default behavior. To override such a setting, use <b>--not-only-annex</b>.</dd> 
 
<dd>When this is combined with --no-content, only the git-annex branch will be pulled.</dd> 
<dt><b>--no-content</b>, <b>-g</b>, <b>--content</b></dt> 
<dd>Use <b>--no-content</b> or <b>-g</b> to avoid downloading (and dropping) the content of annexed files, and also prevent doing any migrations of content.</dd> 
 
<dd>If you often use <b>--no-content</b>, you can set the <b>annex.synccontent</b> configuration to false to prevent downloading content by default. The <b>--content</b> option overrides that configuration.</dd> 
 
<dd>To only prevent only migrations of content, you can set the <b>annex.syncmigrations</b> configuration to false. The <b>--content</b> option overrides that configuration as well.</dd> 
<dt><b>--content-of=path</b> <b>-C path</b></dt> 
<dd>Only download (and drop) annexed files in the given path.</dd> 
 
<dd>This option can be repeated multiple times with different paths.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Usually this command operates on annexed files in the current branch. This option makes it operate on all available versions of all annexed files (when preferred content settings allow).</dd> 
 
<dd>Note that preferred content settings that use <b>include=</b> or <b>exclude=</b> will only match the version of files currently in the work tree, but not past versions of files.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel pulling with up to the specified number of jobs running at once. For example: <b>-J10</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
 
<dd>(Note that git pulls are not done in parallel because that tends to be less efficient.)</dd> 
<dt><b>--allow-unrelated-histories</b>, <b>--no-allow-unrelated-histories</b></dt> 
<dd>Passed on to <b>git merge</b>, to control whether or not to merge histories that do not share a common ancestor.</dd> 
<dt><b>--resolvemerge</b>, <b>--no-resolvemerge</b></dt> 
<dd>By default, merge conflicts are automatically handled by this command. When two conflicting versions of a file have been committed, both will be added to the tree, under different filenames. For example, file &quot;foo&quot; would be replaced with &quot;foo.variant-A&quot; and &quot;foo.variant-B&quot;. (See git-annex-resolvemerge(1) for details.)</dd> 
 
<dd>Use <b>--no-resolvemerge</b> to disable this automatic merge conflict resolution. It can also be disabled by setting <b>annex.resolvemerge</b> to false.</dd> 
<dt><b>--backend</b></dt> 
<dd>Specifies which key-value backend to use when importing from a special remote.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-push(1)</p>
<p>git-annex-sync(1)</p>
<p>git-annex-preferred-content(1)</p>
<p>git-annex-satisfy(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
