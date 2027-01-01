---
title: "git-annex-sync(1)"
name: "git-annex-sync"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-sync/"
description: "git-annex-sync – synchronize local repository with remotes"
---

<p>git-annex-sync – synchronize local repository with remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex sync [remote ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command synchronizes the local repository with its remotes.</p>
<p>This command first commits any local changes to files that have previously been added to the repository. Then it does the equivilant of git-annex-pull(1) followed by git-annex-push(1).</p>
<p>However, unlike those commands, this command does not transfer annexed content by default. That will change in a future version of git-annex, when syncing with repositories that have preferred content configured.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--content</b>, <b>--no-content</b>, <b>-g</b></dt> 
 
 
<dd>The --content option causes the content of annexed files to also be pulled and pushed.</dd> 
 
<dd>The --no-content and -g options cause the content of annexed files to not be pulled and pushed.</dd> 
 
<dd>The <b>annex.synccontent</b> configuration can be set to true to make <b>--content</b> be enabled by default.</dd> 
<dt><b>--content-of=path</b> <b>-C path</b></dt> 
<dd>This option causes the content of annexed files in the given path to also be pulled and pushed.</dd> 
 
<dd>This option can be repeated multiple times with different paths.</dd> 
 
<dd>Note that this option does not prevent exporting other files to an &quot;exporttree=yes&quot; remote.</dd> 
<dt><b>--commit</b>, <b>--no-commit</b></dt> 
<dd>A commit is done by default (unless <b>annex.autocommit</b> is set to false).</dd> 
 
<dd>Use --no-commit to avoid committing local changes.</dd> 
<dt><b>--message=msg</b> <b>-m msg</b></dt> 
<dd>Use this option to specify a commit message.</dd> 
 
<dd>If multiple -m options are given, their values are concatenated as separate paragraphs.</dd> 
<dt><b>--pull</b>, <b>--no-pull</b></dt> 
<dd>Use this option to disable pulling.</dd> 
 
<dd>When <b>remote.&lt;name&gt;.annex-sync</b> is set to false, pulling is disabled for that remote, and using <b>--pull</b> will not enable it.</dd> 
<dt><b>--push</b>, <b>--no-push</b> </dt> 
<dd>Use this option to disable pushing.</dd> 
 
<dd>When <b>remote.&lt;name&gt;.annex-sync</b> is set to false, pushing is disabled for that remote, and using <b>--push</b> will not enable it.</dd> 
<dt>Also all options supported by git-annex-pull(1) and</dt> 
<dd>git-annex-push(1) can be used.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-pull(1)</p>
<p>git-annex-push(1)</p>
<p>git-annex-assist(1)</p>
<p>git-annex-satisfy(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
