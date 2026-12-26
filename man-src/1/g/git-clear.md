---

title: "git-clear(1)"
name: "git-clear"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clear/"
description: "git-clear – Rigorously clean up a repository"
---

<p><b>git-clear</b> - Rigorously clean up a repository</p> <h2>SYNOPSIS</h2>
<pre><code>git-clear</code></pre><h2>DESCRIPTION</h2>
<p>Clears the repository to a state that it looks as if it was freshly cloned with the current HEAD. Basically it is a git-reset --hard together with deletion of all untracked files that reside inside the working directory, including those in .gitignore.</p> <h2>OPTIONS</h2>
<p>-f, --force</p>
<p>Force the clean, with no warning to the user</p>
<p>-h, --help, ?</p>
<p>Display usage</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Clears the repo, with user confirmation required.</dd>
<dd>$ git clear</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Clears the repo, without user confirmation.</dd>
<dd>$ git clear -f</dd></dl> <h2>AUTHOR</h2>
<p>Written by Daniel 'grindhold' Brendle &lt;<i>grindhold@gmx.net</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
