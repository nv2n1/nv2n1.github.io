---
title: "Clang::Cursor(3)"
name: "clang-cursor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clang-cursor/"
description: "Clang::Cursor – Clang cursor class"
---

<p>Clang::Cursor – Clang cursor class</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>DESCRIPTION</h2>
<p>A &quot;Clang::Cursor&quot; represents an element in the abstract syntax tree of a translation unit.</p> <h2>METHODS</h2> <h3>kind( )</h3>
<p>Retrieve the Clang::CursorKind of the given cursor.</p> <h3>type( )</h3>
<p>Retrieve the Clang::Type of the entity referenced by the given cursor.</p> <h3>spelling( )</h3>
<p>Retrieve the name for the entity referenced by the given cursor.</p> <h3>num_arguments( )</h3>
<p>Retrieve the number of arguments referenced by the given cursor.</p> <h3>displayname( )</h3>
<p>Return the display name for the entity referenced by the given cursor.</p> <h3>children( )</h3>
<p>Retrieve a list of the children of the given cursor. The children are &quot;Clang::Cursor&quot; objects too.</p> <h3>is_pure_virtual( )</h3>
<p>Determine whether the given cursor kind represents a pure virtual method.</p> <h3>is_virtual( )</h3>
<p>Determine whether the given cursor kind represents a virtual method.</p> <h3>location( )</h3>
<p>Retrieve the location of the given cursor. This function returns five values: a string containing the source file name, an integer containing the initial line number, an integer containing the initial column number, an integer containing the final line number, and another integer containing the final column number.</p> <h3>access_specifier( )</h3>
<p>Retrieve the access of the given cursor. This can return the following values: &quot;invalid&quot;, &quot;public&quot;, &quot;protected&quot; or &quot;private&quot;. Note that this only works for C++ code, it will return &quot;invalid&quot; for C functions.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
