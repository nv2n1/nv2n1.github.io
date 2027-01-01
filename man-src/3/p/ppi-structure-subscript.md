---
title: "PPI::Structure::Subscript(3)"
name: "ppi-structure-subscript"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-structure-subscript/"
description: "PPI::Structure::Subscript – Braces that represent an array or hash subscript"
---

<p>PPI::Structure::Subscript – Braces that represent an array or hash subscript</p> <h2>SYNOPSIS</h2>
<pre><code>  # The end braces for all of the following are subscripts
  $foo-&gt;[...]
  $foo[...]
  $foo{...}[...]
  $foo-&gt;{...}
  $foo{...}
  $foo[]{...}</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Structure::Subscript
  isa PPI::Structure
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Structure::Subscript&quot; is the class used for square and curly braces that specify one element of an array or hash (or a slice/subset of an array or hash)</p> <h2>METHODS</h2>
<p>&quot;PPI::Structure::Subscript&quot; has no methods beyond those provided by the standard PPI::Structure, PPI::Node and PPI::Element methods.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
