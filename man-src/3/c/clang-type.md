---
title: "Clang::Type(3)"
name: "clang-type"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clang-type/"
description: "Clang::Type – Clang type class"
---

<p>Clang::Type – Clang type class</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>DESCRIPTION</h2>
<p>A &quot;Clang::Type&quot; represents the type of an element in the AST.</p> <h2>METHODS</h2> <h3>declaration( )</h3>
<p>Retrieve the Clang::Cursor that points to the declaration of the given type.</p> <h3>kind( )</h3>
<p>Retrieve the Clang::TypeKind of the given type.</p> <h3>is_const( )</h3>
<p>Determine whether the given type has the &quot;const&quot; qualifier.</p> <h3>is_volatile( )</h3>
<p>Determine whether the given type has the &quot;volatile&quot; qualifier.</p> <h3>is_restrict( )</h3>
<p>Determine whether the given type has the &quot;restrict&quot; qualifier.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
