---
title: "git-annex-forget(1)"
name: "git-annex-forget"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-forget/"
description: "git-annex-forget – prune git-annex branch history"
---

<p>git-annex-forget – prune git-annex branch history</p> <h2>SYNOPSIS</h2>
<pre><code>git annex forget</code></pre><h2>DESCRIPTION</h2>
<p>Causes the git-annex branch to be rewritten, throwing away historical data about past locations of files. The resulting branch will use less space, but <b>git annex log</b> will not be able to show where files used to be located.</p>
<p>When this rewritten branch is merged into other clones of the repository, <b>git-annex</b> will automatically perform the same rewriting to their local <b>git-annex</b> branches. So the forgetfulness will automatically propagate out from its starting point until all repositories running git-annex have forgotten their old history. (You may need to force git to push the branch to any git repositories not running git-annex.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--drop-dead</b></dt> 
 
 
<dd>Also prune references to repositories that have been marked as dead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-dead(1)</p>
<p>git-annex-filter-branch(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
