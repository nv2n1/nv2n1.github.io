---

title: "git-local-commits(1)"
name: "git-local-commits"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-local-commits/"
description: "git-local-commits – List local commits"
---

<p><b>git-local-commits</b> - List local commits</p> <h2>SYNOPSIS</h2>
<pre><code>git-local-commits &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Lists commits in the local branch that have not been pushed to the remote tracked branch. This requires that HEAD points to a branch which is tracking another branch.</p> <h2>OPTIONS</h2>
<p>&lt;args&gt;</p>
<p>All arguments passed to <b>git-local-commits</b> will be passed directly to <b>git-log</b>.</p> <h2>EXAMPLES</h2>
<pre>$ git local-commits --graph</pre> <h2>AUTHOR</h2>
<p>Written by Michael Komitee &lt;<i>mkomitee@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
