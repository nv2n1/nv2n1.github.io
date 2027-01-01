---
title: "git-annex-merge(1)"
name: "git-annex-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-merge/"
description: "git-annex-merge – merge changes from remotes"
---

<p>git-annex-merge – merge changes from remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex merge [branch]</code></pre><h2>DESCRIPTION</h2>
<p>When run without any parameters, this performs the same merging (and merge conflict resolution) that is done by the <b>git-annex pull</b> and <b>git-annex sync</b> commands, but without uploading or downloading any data.</p>
<p>When a branch to merge is specified, this merges it into the current branch, using the same merge conflict resolution as the <b>git-annex pull</b> command. This is especially useful on an adjusted branch, because it applies the same adjustment to the branch before merging it.</p>
<p>When annex.resolvemerge is set to false, merge conflict resolution will not be done.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--allow-unrelated-histories</b>, <b>--no-allow-unrelated-histories</b></dt> 
 
 
<dd>Passed on to <b>git merge</b>, to control whether or not to merge histories that do not share a common ancestor.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also, the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-pull(1)</p>
<p>git-annex-sync(1)</p>
<p>git-annex-adjust(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
