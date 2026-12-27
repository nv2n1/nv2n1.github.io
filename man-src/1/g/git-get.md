---
title: "git-get(1)"
name: "git-get"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-get/"
description: "git-get – Clone a Git repository under a configured directory"
---

<p><b>git-get</b> - Clone a Git repository under a configured directory</p> <h2>SYNOPSIS</h2>
<pre><code>git-get &lt;url&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Clones a Git repository under the directory specified by the Git configuration <b>git-extras.get.clone-path</b></p> <h2>EXAMPLES</h2>
<pre>$ git config --add git-extras.get.clone-path &quot;$HOME/some-dir&quot;
$ git get 'https://github.com/hyperupcall/bake'
Cloning into '/home/&lt;user&gt;/some-dir/bake'...
remote: Enumerating objects: 1199, done.
remote: Counting objects: 100% (378/378), done.
remote: Compressing objects: 100% (174/174), done.
remote: Total 1199 (delta 163), reused 357 (delta 146), pack-reused 821
Receiving objects: 100% (1199/1199), 3.05 MiB | 9.85 MiB/s, done.
Resolving deltas: 100% (515/515), done.
$</pre> <h2>AUTHOR</h2>
<p>Written by Edwin Kofler &lt;<i>edwin@kofler.dev</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
