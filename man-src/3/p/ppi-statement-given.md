---
title: "PPI::Statement::Given(3)"
name: "ppi-statement-given"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-given/"
description: "PPI::Statement::Given – A given-when statement"
---

<p>PPI::Statement::Given – A given-when statement</p> <h2>SYNOPSIS</h2>
<pre><code>  given ( foo ) {
      say $_;
  }</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Given
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Statement::Given&quot; objects are used to describe switch statements, as described in perlsyn.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Given&quot; has no methods beyond those provided by the standard PPI::Structure, PPI::Node and PPI::Element methods.</p> <h2>TO DO</h2>
<p>- Write unit tests for this package</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
