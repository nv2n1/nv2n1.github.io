---

title: "git-root(1)"
name: "git-root"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-root/"
description: "git-root – show path of root"
---

<p><b>git-root</b> - show path of root</p> <h2>SYNOPSIS</h2>
<pre><code>git root OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p>print the path for the root directory of git repo</p> <h2>OPTIONS</h2>
<p>-r, --relative</p>
<p>show the relative path from root directory to current directory</p> <h2>EXAMPLES</h2>
<pre>$ cd .../git-extras/bin
$ git root -r
bin/
$ git root
/home/.../git-extras
$ cd `git root`
$ pwd
/home/.../git-extras
# then we can
$ git add . &amp;&amp; git commit</pre> <h2>AUTHOR</h2>
<p>Written by spacewander &lt;<i>spacewanderlzx@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
