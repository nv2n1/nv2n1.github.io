---
title: "dom-new-git-repo(1)"
name: "dom-new-git-repo"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dom-new-git-repo/"
description: "dom-new-git-repo – Creates a new Git repository in pkg-ocaml-maint space"
---

<p>dom-new-git-repo – Creates a new Git repository in pkg-ocaml-maint space</p> <h2>SYNOPSIS</h2>
<pre><code>dom-new-git-repo name [tarball]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new git repository belonging to the pkg-ocaml-maint project on alioth.debian.org. (pkg-ocaml-maint is a collaborative package maintenance project, aimed at maintaining packages related to the OCaml programming language.)</p>
<p>After repository creation, notifications (IRC, commit mailing list) are setup and the needed changes are pushed to alioth.</p>
<p>If the option &lt;term&gt;<b>--notifications</b>&lt;/term&gt; is passed instead of a tarball name, and the command is executed outside of a Git repository, then the only effect is to create a new empty Git repository (if it doesn't exist) and to set up notifications.</p> <h2>OPTIONS</h2>
<p><b>name</b></p>
<p>Package name</p>
<p><b>tarball</b></p>
<p>Upstream tarball</p> <h2>ENVIRONMENT</h2>
<p><b>DOM_ALIOTH_USER</b></p>
<p>Alioth username</p> <h2>SEE ALSO</h2>
<p><b> dom-git-checkout </b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mehdi Dogguy</b> &lt;mehdi@debian.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Mehdi Dogguy</p>
