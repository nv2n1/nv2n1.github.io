---

title: "git-delete-branch(1)"
name: "git-delete-branch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-delete-branch/"
description: "git-delete-branch – Delete branches"
---

<p><b>git-delete-branch</b> - Delete branches</p> <h2>SYNOPSIS</h2>
<pre><code>git-delete-branch &lt;branchname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Deletes local and remote branch named &lt;branchname&gt;. Note that local deletion fails if the branch is checked out.</p> <h2>OPTIONS</h2>
<p>&lt;branchname&gt;</p>
<p>The name of the branch to delete. If multiple branches are provided, then they will all be deleted.</p> <h2>EXAMPLES</h2>
<pre>$ git delete-branch integration
$ git delete-branch integration bug/1234</pre> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
