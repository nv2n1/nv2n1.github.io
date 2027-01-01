---
title: "PPI::Statement::Expression(3)"
name: "ppi-statement-expression"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-expression/"
description: "PPI::Statement::Expression – A generic and non-specialised statement"
---

<p>PPI::Statement::Expression – A generic and non-specialised statement</p> <h2>SYNOPSIS</h2>
<pre><code>  $foo = bar;
  ("Hello World!");
  do_this();</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Expression
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;PPI::Statement::Expression&quot; is a normal statement that is evaluated, may or may not assign, may or may not have side effects, and has no special or redeeming features whatsoever.</p>
<p>It provides a default for all statements that don't fit into any other classes.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Expression&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
