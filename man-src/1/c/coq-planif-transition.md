---
title: "coq-planif-transition(1)"
name: "coq-planif-transition"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coq-planif-transition/"
description: "coq-planif-transition – planification of a transition"
---

<p>coq-planif-transition – planification of a transition</p>
 <h2>SYNOPSIS</h2>
<pre><code>coq-planif-transition [--org-mode] srcpkg1 ... srcpkgN</code></pre><h2>DESCRIPTION</h2>
<p>This script can be used when new versions of Coq packages get released, to check everything is ok with the rest of the stack.</p>
<p>You're supposed to call it with a space-separated list of packages with a new version, and the result is generally several lines of space-separated package names corresponding to what needs to be rebuilt, where packages on the same line can be compiled at the same time.</p>
<p>To make this planning on package compilation and testing easier, the <b>--org-mode</b> option gives an output suitable for insertion in an Emacs org-mode file.</p>
<p>If you use sbuild to compile the packages, with sbuild configured with a local repo, you can then put the packages in the repo step by step and check that the new versions don't break anything.</p>
 <h2>EXAMPLES</h2>
<p>coq-planif-transition ssreflect coq-stdpp</p>
 <h2>AUTHORS</h2>
<p>Julien Puydt &lt;jpuydt@debian.org&gt;</p>
