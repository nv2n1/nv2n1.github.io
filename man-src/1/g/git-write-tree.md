---

title: "git-write-tree(1)"
name: "git-write-tree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-write-tree/"
description: "git-write-tree – Create a tree object from the current index"
---

<p>git-write-tree – Create a tree object from the current index</p> <h2>SYNOPSIS</h2>
<pre><code>git write-tree [--missing-ok] [--prefix=&lt;prefix&gt;/]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a tree object using the current index. The name of the new tree object is printed to standard output.</p>
<p>The index must be in a fully merged state.</p>
<p>Conceptually, <b>git</b> <b>write-tree</b> sync()s the current index contents into a set of tree files. In order to have that match what is actually in your directory right now, you need to have done a <b>git</b> <b>update-index</b> phase before you did the <b>git</b> <b>write-tree</b>.</p> <h2>OPTIONS</h2>
<p><b>--missing-ok</b></p>
<p>Normally <b>git</b> <b>write-tree</b> ensures that the objects referenced by the directory exist in the object database. This option disables this check.</p>
<p><b>--prefix=</b><i>&lt;prefix&gt;</i><b>/</b></p>
<p>Writes a tree object that represents a subdirectory <i>&lt;prefix&gt;</i>. This can be used to write the tree object for a subproject that is in the named subdirectory.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
