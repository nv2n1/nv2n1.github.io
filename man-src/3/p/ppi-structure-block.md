---
title: "PPI::Structure::Block(3)"
name: "ppi-structure-block"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-structure-block/"
description: "PPI::Structure::Block – Curly braces representing a code block"
---

<p>PPI::Structure::Block – Curly braces representing a code block</p> <h2>SYNOPSIS</h2>
<pre><code>  sub foo { ... }
  
  grep { ... } @list;
  
  if ( condition ) {
      ...
  }
  
  LABEL: {
      ...
  }</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Structure::Block
  isa PPI::Structure
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Structure::Block&quot; is the class used for all curly braces that represent code blocks. This includes subroutines, compound statements and any other block braces.</p> <h2>METHODS</h2>
<p>&quot;PPI::Structure::Block&quot; has no methods beyond those provided by the standard PPI::Structure, PPI::Node and PPI::Element methods.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
