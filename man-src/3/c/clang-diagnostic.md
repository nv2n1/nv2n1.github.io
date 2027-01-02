---
title: "Clang::Diagnostic(3)"
name: "clang-diagnostic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clang-diagnostic/"
description: "Clang::Diagnostic – Clang diagnostic class"
---

<p>Clang::Diagnostic – Clang diagnostic class</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>DESCRIPTION</h2>
<p>A &quot;Clang::Diagnostic&quot; represents a diagnostic reported by the compiler.</p> <h2>METHODS</h2> <h3>format( $with_source )</h3>
<p>Format the given &quot;Clang::Diagnostic&quot; as string. If $with_source is true, the stringified source location of the diagnostic will be included.</p> <h3>location( )</h3>
<p>Retrieve the location of the given diagnostic. This function returns three values: a string containing the source file name, an integer containing the line number and another integer containing the column number.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
