---
title: "PPI::Structure::Unknown(3)"
name: "ppi-structure-unknown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-structure-unknown/"
description: "PPI::Structure::Unknown – An unknown or unresolved brace structure"
---

<p>PPI::Structure::Unknown – An unknown or unresolved brace structure</p> <h2>INHERITANCE</h2>
<pre>  PPI::Structure::Unknown
  isa PPI::Structure
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Structure::Unknown&quot; is class for braces whose type is unknown, or temporarily unknown.</p>
<p>It primarily exists temporarily inside the lexer. Although some types of braces can be determined immediately at opening, there are a number of different brace types that can only be correctly identified after the braces are closed.</p>
<p>A structure is typed as unknown during this period it is indeterminate.</p>
<p>A &quot;PPI::Structure::Unknown&quot; object should not <b>ever</b> make it out of the lexer without being converted to its final type. Any time you encounter this class in a PDOM tree it should be considered a bug and reported accordingly.</p> <h2>METHODS</h2>
<p>&quot;PPI::Structure::Unknown&quot; has no methods beyond those provided by the standard PPI::Structure, PPI::Node and PPI::Element methods.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
