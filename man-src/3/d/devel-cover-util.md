---
title: "Devel::Cover::Util(3)"
name: "devel-cover-util"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-util/"
description: "Devel::Cover::Util – Utility subroutines for Devel::Cover"
---

<p>Devel::Cover::Util – Utility subroutines for Devel::Cover</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::Cover::Util "remove_contained_paths";</code></pre><h2>DESCRIPTION</h2>
<p>This module utility subroutines for Devel::Cover.</p> <h2>SUBROUTINES</h2> <h3>remove_contained_paths</h3>
<pre> @Inc = remove_contained_paths(getcwd, @Inc);
</pre>
<p>Remove certain paths from a list of paths.</p> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
