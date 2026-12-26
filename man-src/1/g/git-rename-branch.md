---

title: "git-rename-branch(1)"
name: "git-rename-branch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-rename-branch/"
description: "git-rename-branch – rename local branch and push to remote"
---

<p><b>git-rename-branch</b> - rename local branch and push to remote</p> <h2>SYNOPSIS</h2>
<pre><code>git-rename-branch &lt;old-branch&gt; &lt;new-branch&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Rename local branch and push the new branch to remote</p> <h2>OPTIONS</h2>
<p>&lt;old-branch&gt;</p>
<p>Old branch whose has to be renamed. This is an optional parameter. If no value is supplied then the current branch will be renamed.</p>
<p>&lt;new-branch&gt;</p>
<p>New branch name</p> <h2>EXAMPLES</h2>
<pre>$ git rename-branch old-name new-name
$ git rename-branch new-name</pre> <h2>AUTHOR</h2>
<p>Written by Hozefa Jodiawalla &lt;<i>hozefarules@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
