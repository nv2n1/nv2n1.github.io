---
title: "git-annex-satisfy(1)"
name: "git-annex-satisfy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-satisfy/"
description: "git-annex-satisfy – transfer and drop content as configured"
---

<p>git-annex-satisfy – transfer and drop content as configured</p> <h2>SYNOPSIS</h2>
<pre><code>git annex satisfy [remote ...]</code></pre><h2>DESCRIPTION</h2>
<p>This transfers and drops content of annexed files to work toward satisfying the preferred content settings of the local repository and remotes.</p>
<p>It does the same thing as <b>git-annex sync --content</b> without the pulling and pushing of git repositories, and without changing the trees that are imported to or exported from special remotes.</p>
<p>Note that it (like git-annex-sync or git-annex-assist) does not work specifically towards satisfying the git-annex-numcopies setting, unless the preferred content setting of the local repository is written to do so by using eg <b>approxlackingcopies=1</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[remote]</b></dt> 
 
 
<dd>By default this command operates on all remotes, except for remotes that have <b>remote.&lt;name&gt;.annex-sync</b> set to false.</dd> 
 
<dd>By specifying the names of remotes (or remote groups), you can control which ones to operate on.</dd> 
<dt><b>--content-of=path</b> <b>-C path</b></dt> 
<dd>Operate on only files in the specified path. The default is to operate on all files in the working tree.</dd> 
 
<dd>This option can be repeated multiple times with different paths.</dd> 
 
<dd>Note that this option does not prevent exporting other files to an &quot;exporttree=yes&quot; remote.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel processing with up to the specified number of jobs running at once. For example: <b>-J10</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Usually this command operates on annexed files in the current branch. This option makes it operate on all available versions of all annexed files (when preferred content settings allow).</dd> 
 
<dd>Note that preferred content settings that use <b>include=</b> or <b>exclude=</b> will only match the version of files currently in the work tree, but not past versions of files.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-sync(1)</p>
<p>git-annex-preferred-content(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
