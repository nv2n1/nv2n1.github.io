---
title: "subs(3)"
name: "subs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-subs/"
description: "subs – Perl pragma to predeclare subroutine names"
---

<p>subs – Perl pragma to predeclare subroutine names</p> <h2>SYNOPSIS</h2>
<pre><code>    use subs qw(frob);
    frob 3..10;</code></pre><h2>DESCRIPTION</h2>
<p>This will predeclare all the subroutines whose names are in the list, allowing you to use them without parentheses (as list operators) even before they're declared.</p>
<p>Unlike pragmas that affect the $^H hints variable, the &quot;use vars&quot; and &quot;use subs&quot; declarations are not lexically scoped to the block they appear in: they affect the entire package in which they appear. It is not possible to rescind these declarations with &quot;no vars&quot; or &quot;no subs&quot;.</p>
<p>See &quot;Pragmatic Modules&quot; in perlmodlib and &quot;strict subs&quot; in strict.</p>
