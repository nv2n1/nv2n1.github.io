---
title: "PPI::Statement::Variable(3)"
name: "ppi-statement-variable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-variable/"
description: "PPI::Statement::Variable – Variable declaration statements"
---

<p>PPI::Statement::Variable – Variable declaration statements</p> <h2>SYNOPSIS</h2>
<pre><code>  # All of the following are variable declarations
  my $foo = 1;
  my ($foo, $bar) = (1, 2);
  our $foo = 1;
  local $foo;
  local $foo = 1;
  LABEL: my $foo = 1;</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Variable
  isa PPI::Statement::Expression
      isa PPI::Statement
          isa PPI::Node
              isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The main intent of the &quot;PPI::Statement::Variable&quot; class is to describe simple statements that explicitly declare new local or global variables.</p>
<p>Note that this does not make it exclusively the only place where variables are defined, and later on you should expect that the &quot;variables&quot; method will migrate deeper down the tree to either PPI::Statement or PPI::Node to recognise this fact, but for now it stays here.</p> <h2>METHODS</h2> <h3>type</h3>
<p>The &quot;type&quot; method checks and returns the declaration type of the statement, which will be one of 'my', 'local', 'our', or 'state'.</p>
<p>Returns a string of the type, or &quot;undef&quot; if the type cannot be detected (which is probably a bug).</p> <h3>variables</h3>
<p>As for several other PDOM Element types that can declare variables, the &quot;variables&quot; method returns a list of the canonical forms of the variables defined by the statement.</p>
<p>Returns a list of the canonical string forms of variables, or the null list if it is unable to find any variables.</p> <h3>symbols</h3>
<p>Returns a list of the variables defined by the statement, as PPI::Token::Symbols.</p> <h2>TO DO</h2>
<p>- Write unit tests for this</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
