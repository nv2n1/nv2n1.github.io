---

title: "git-mktree(1)"
name: "git-mktree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mktree/"
description: "git-mktree – Build a tree-object from ls-tree formatted text"
---

<p>git-mktree – Build a tree-object from ls-tree formatted text</p> <h2>SYNOPSIS</h2>
<pre><code>git mktree [-z] [--missing] [--batch]</code></pre><h2>DESCRIPTION</h2>
<p>Reads standard input in non-recursive <b>ls-tree</b> output format, and creates a tree object. The order of the tree entries is normalized by mktree so pre-sorting the input is not required. The object name of the tree object built is written to the standard output.</p> <h2>OPTIONS</h2>
<p>-z</p>
<p>Read the NUL-terminated <b>ls-tree</b> <b>-z</b> output instead.</p>
<p>--missing</p>
<p>Allow missing objects. The default behaviour (without this option) is to verify that each tree entry’s hash identifies an existing object. This option has no effect on the treatment of gitlink entries (aka &quot;submodules&quot;) which are always allowed to be missing.</p>
<p>--batch</p>
<p>Allow building of more than one tree object before exiting. Each tree is separated by a single blank line. The final newline is optional. Note - if the <b>-z</b> option is used, lines are terminated with NUL.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
