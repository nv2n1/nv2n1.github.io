---
title: "PPI::Statement::Null(3)"
name: "ppi-statement-null"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-null/"
description: "PPI::Statement::Null – A useless null statement"
---

<p>PPI::Statement::Null – A useless null statement</p> <h2>SYNOPSIS</h2>
<pre><code>  my $foo = 1;
  
  ; # &lt;-- Null statement
  
  my $bar = 1;</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Null
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Statement::Null&quot; is a utility class designed to handle situations where PPI encounters a naked statement separator.</p>
<p>Although strictly speaking, the semicolon is a statement <b>separator</b> and not a statement <b>terminator</b>, PPI considers a semicolon to be a statement terminator under most circumstances.</p>
<p>In any case, the null statement has no purpose, and can be safely deleted with no ill effect.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Null&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
