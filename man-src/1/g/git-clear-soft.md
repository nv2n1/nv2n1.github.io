---

title: "git-clear-soft(1)"
name: "git-clear-soft"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clear-soft/"
description: "git-clear-soft – Soft clean up a repository"
---

<p><b>git-clear-soft</b> - Soft clean up a repository</p> <h2>SYNOPSIS</h2>
<pre><code>git-clear-soft</code></pre><h2>DESCRIPTION</h2>
<p>Clears the repository to a state that it looks as if it was freshly cloned with the current HEAD, however, preserving all changes that are located in files and directories listed in .gitignore. It is a git-reset --hard together with deletion of all untracked files that reside inside the working directory, excluding those in .gitignore.</p> <h2>EXAMPLES</h2>
<p>Clears the repo.</p>
<dl> 
 
<dd> <pre>$ git clear-soft</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Modified version of script written by Daniel 'grindhold' Brendle &lt;<i>grindhold@gmx.net</i>&gt; by Matiss Treinis &lt;<i>mrtreinis@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
