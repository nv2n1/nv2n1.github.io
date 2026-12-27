---
title: "git-rename-remote(1)"
name: "git-rename-remote"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-rename-remote/"
description: "git-rename-remote – Rename a remote"
---

<p><b>git-rename-remote</b> - Rename a remote</p> <h2>SYNOPSIS</h2>
<pre><code>git-rename-remote &lt;old-remote-name&gt; &lt;new-remote-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Rename a git remote regardless of name conflict, and then list current git remotes</p> <h2>OPTIONS</h2>
<p>&lt;old-remote-name&gt;</p>
<p>The name of the remote you want to rename.</p>
<p>&lt;new-remote-name&gt;</p>
<p>The new name of the remote.</p> <h2>EXAMPLES</h2>
<pre>$ git remote -v
origin	git@myserver.com:myuser/foo.git (fetch)
origin	git@myserver.com:myuser/foo.git (push)
upstream	git@myserver.com:myuser/bar.git (fetch)
upstream	git@myserver.com:myuser/bar.git (push)
$ git-rename-remote upstream origin
origin	git@myserver.com:myuser/bar.git (fetch)
origin	git@myserver.com:myuser/bar.git (push)</pre> <h2>AUTHOR</h2>
<p>Written by timfeirg &lt;<i>kkcocogogo@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
