---
title: "vars(3)"
name: "vars"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vars/"
description: "vars – Perl pragma to predeclare global variable names"
---

<p>vars – Perl pragma to predeclare global variable names</p> <h2>SYNOPSIS</h2>
<pre><code>    use vars qw($frob @mung %seen);</code></pre><h2>DESCRIPTION</h2>
<p>NOTE: For use with variables in the current package for a single scope, the functionality provided by this pragma has been superseded by &quot;our&quot; declarations, available in Perl v5.6.0 or later, and use of this pragma is discouraged. See &quot;our&quot; in perlfunc.</p>
<p>This pragma will predeclare all the variables whose names are in the list, allowing you to use them under &quot;use strict&quot;, and disabling any typo warnings for them.</p>
<p>Unlike pragmas that affect the $^H hints variable, the &quot;use vars&quot; and &quot;use subs&quot; declarations are not lexically scoped to the block they appear in: they affect the entire package in which they appear. It is not possible to rescind these declarations with &quot;no vars&quot; or &quot;no subs&quot;.</p>
<p>Packages such as the <b>AutoLoader</b> and <b>SelfLoader</b> that delay loading of subroutines within packages can create problems with package lexicals defined using my(). While the <b>vars</b> pragma cannot duplicate the effect of package lexicals (total transparency outside of the package), it can act as an acceptable substitute by pre-declaring global symbols, ensuring their availability to the later-loaded routines.</p>
<p>See &quot;Pragmatic Modules&quot; in perlmodlib.</p>
