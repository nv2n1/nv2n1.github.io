---
title: "Clang::Index(3)"
name: "clang-index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clang-index/"
description: "Clang::Index – Clang index class"
---

<p>Clang::Index – Clang index class</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>DESCRIPTION</h2>
<p>A &quot;Clang::Index&quot; represents a set of translation units that would typically be linked together into an executable or library.</p> <h2>METHODS</h2> <h3>new( $exclude_declarations )</h3>
<p>Create a new &quot;Clang::Index&quot; object.</p> <h3>parse( $filename )</h3>
<p>Parse the file $filename and retrieve the corresponding Clang::TUnit.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
