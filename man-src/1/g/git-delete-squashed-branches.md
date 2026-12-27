---
title: "git-delete-squashed-branches(1)"
name: "git-delete-squashed-branches"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-delete-squashed-branches/"
description: "git-delete-squashed-branches – Delete branches that were squashed"
---

<p><b>git-delete-squashed-branches</b> - Delete branches that were squashed</p> <h2>SYNOPSIS</h2>
<pre><code>git-delete-squashed-branches [--proceed, -p] [&lt;branch-name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Deletes all git branches that have been &quot;squash-merged&quot; into <b>branch-name</b>.</p> <h2>OPTIONS</h2>
<p>--proceed, -p</p>
<p>Proceed with the next branch even if the current branch cannot be deleted (e.g. because it is checked out in a worktree)</p>
<p>&lt;branch-name&gt;</p>
<p>The target branch were the &quot;squashed-merged&quot; branches were committed to. If no value is given, then the current checked out branch will be used.</p> <h2>EXAMPLES</h2>
<p>Delete all branches that were &quot;squash-merged&quot; into the current checked out branch.</p>
<dl> 
 
<dd> <pre>$ git delete-squashed-branches</pre> </dd> 
 

</dl>
<p>Delete all branches that were &quot;squash-merged&quot; into the <b>main</b> branch. This will checkout the target branch and leave you on said branch after the command has completed.</p>
<dl> 
 
<dd> <pre>$ git delete-squashed-branches main</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Teddy Katz &lt;<i>teddy.katz@gmail.com</i>&gt; and Vladimir Jimenez &lt;<i>me@allejo.io</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
