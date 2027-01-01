---
title: "PPI::Statement::Compound(3)"
name: "ppi-statement-compound"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-compound/"
description: "PPI::Statement::Compound – Describes all compound statements"
---

<p>PPI::Statement::Compound – Describes all compound statements</p> <h2>SYNOPSIS</h2>
<pre><code>  # A compound if statement
  if ( foo ) {
      bar();
  } else {
      baz();
  }
  # A compound loop statement
  foreach ( @list ) {
      bar($_);
  }</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Compound
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Statement::Compound&quot; objects are used to describe all current forms of compound statements, as described in perlsyn.</p>
<p>This covers blocks using &quot;if&quot;, &quot;unless&quot;, &quot;for&quot;, &quot;foreach&quot;, &quot;while&quot;, and &quot;continue&quot;. Please note this does <b>not</b> cover &quot;simple&quot; statements with trailing conditions. Please note also that &quot;do&quot; is also not part of a compound statement.</p>

<pre>  # This is NOT a compound statement
  my $foo = 1 if $condition;
  # This is also not a compound statement
  do { ... } until $condition;
</pre> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Compound&quot; has a number of methods in addition to the standard PPI::Statement, PPI::Node and PPI::Element methods.</p> <h3>type</h3>
<p>The &quot;type&quot; method returns the syntactic type of the compound statement.</p>
<p>There are four basic compound statement types.</p>
<p>The 'if' type includes all variations of the if and unless statements, including any 'elsif' or 'else' parts of the compound statement.</p>
<p>The 'while' type describes the standard while and until statements, but again does <b>not</b> describes simple statements with a trailing while.</p>
<p>The 'for' type covers the C-style for loops, regardless of whether they were declared using 'for' or 'foreach'.</p>
<p>The 'foreach' type covers loops that iterate over collections, regardless of whether they were declared using 'for' or 'foreach'.</p>
<p>All of the compounds are a variation on one of these four.</p>
<p>Returns the simple string 'if', 'for', 'foreach' or 'while', or &quot;undef&quot; if the type cannot be determined.</p> <h2>TO DO</h2>
<p>- Write unit tests for this package</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
