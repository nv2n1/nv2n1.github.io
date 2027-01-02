---
title: "Clang::CursorKind(3)"
name: "clang-cursorkind"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clang-cursorkind/"
description: "Clang::CursorKind – Clang cursor kind class"
---

<p>Clang::CursorKind – Clang cursor kind class</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>DESCRIPTION</h2>
<p>A &quot;Clang::CursorKind&quot; describes the kind of entity that a cursor refers to.</p> <h2>METHODS</h2> <h3>spelling( )</h3>
<p>Retrieve the name of the given cursor kind.</p> <h3>is_declaration( )</h3>
<p>Determine whether the given cursor kind represents a declaration.</p> <h3>is_reference( )</h3>
<p>Determine whether the given cursor kind represents a reference.</p> <h3>is_expression( )</h3>
<p>Determine whether the given cursor kind represents an expression.</p> <h3>is_statement( )</h3>
<p>Determine whether the given cursor kind represents a statement.</p> <h3>is_attribute( )</h3>
<p>Determine whether the given cursor kind represents an attribute.</p> <h3>is_invalid( )</h3>
<p>Determine whether the given cursor kind represents an invalid cursor.</p> <h3>is_tunit( )</h3>
<p>Determine whether the given cursor kind represents a translation unit.</p> <h3>is_preprocessing( )</h3>
<p>Determine whether the given cursor kind represents a preprocessing element.</p> <h3>is_unexposed( )</h3>
<p>Determine whether the given cursor kind represents an unexposed piece of the AST.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
