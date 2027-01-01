---
title: "PPI::Statement(3)"
name: "ppi-statement"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement/"
description: "PPI::Statement – The base class for Perl statements"
---

<p>PPI::Statement – The base class for Perl statements</p> <h2>INHERITANCE</h2>
<pre>  PPI::Statement
  isa PPI::Node
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>PPI::Statement is the root class for all Perl statements. This includes (from perlsyn) &quot;Declarations&quot;, &quot;Simple Statements&quot; and &quot;Compound Statements&quot;.</p>
<p>The class PPI::Statement itself represents a &quot;Simple Statement&quot; as defined in the perlsyn manpage.</p> <h2>STATEMENT CLASSES</h2>
<p>Please note that unless documented themselves, these classes are yet to be frozen/finalised. Names may change slightly or be added or removed.</p> <h3>PPI::Statement::Scheduled</h3>
<p>This covers all &quot;scheduled&quot; blocks, chunks of code that are executed separately from the main body of the code, at a particular time. This includes all &quot;BEGIN&quot;, &quot;CHECK&quot;, &quot;UNITCHECK&quot;, &quot;INIT&quot; and &quot;END&quot; blocks.</p> <h3>PPI::Statement::Package</h3>
<p>A package declaration, as defined in perlfunc.</p> <h3>PPI::Statement::Include</h3>
<p>A statement that loads or unloads another module.</p>
<p>This includes 'use', 'no', and 'require' statements.</p> <h3>PPI::Statement::Sub</h3>
<p>A named subroutine declaration, or forward declaration</p> <h3>PPI::Statement::Variable</h3>
<p>A variable declaration statement. This could be either a straight declaration or also be an expression.</p>
<p>This includes all 'my', 'state', 'local' and 'our' statements.</p> <h3>PPI::Statement::Compound</h3>
<p>This covers the whole family of 'compound' statements, as described in perlsyn.</p>
<p>This includes all statements starting with 'if', 'unless', 'for', 'foreach' and 'while'. Note that this does NOT include 'do', as it is treated differently.</p>
<p>All compound statements have implicit ends. That is, they do not end with a ';' statement terminator.</p> <h3>PPI::Statement::Break</h3>
<p>A statement that breaks out of a structure.</p>
<p>This includes all of 'redo', 'goto', 'next', 'last' and 'return' statements.</p> <h3>PPI::Statement::Given</h3>
<p>The kind of statement introduced in Perl 5.10 that starts with 'given'. This has an implicit end.</p> <h3>PPI::Statement::When</h3>
<p>The kind of statement introduced in Perl 5.10 that starts with 'when' or 'default'. This also has an implicit end.</p> <h3>PPI::Statement::Data</h3>
<p>A special statement which encompasses an entire &quot;__DATA__&quot; block, including the initial '__DATA__' token itself and the entire contents.</p> <h3>PPI::Statement::End</h3>
<p>A special statement which encompasses an entire __END__ block, including the initial '__END__' token itself and the entire contents, including any parsed PPI::Token::POD that may occur in it.</p> <h3>PPI::Statement::Expression</h3>
<p>PPI::Statement::Expression is a little more speculative, and is intended to help represent the special rules relating to &quot;expressions&quot; such as in:</p>

<pre>  # Several examples of expression statements
  
  # Boolean conditions
  if ( expression ) { ... }
  
  # Lists, such as for arguments
  Foo-&gt;bar( expression )
</pre> <h3>PPI::Statement::Null</h3>
<p>A null statement is a special case for where we encounter two consecutive statement terminators. ( ;; )</p>
<p>The second terminator is given an entire statement of its own, but one that serves no purpose. Hence a 'null' statement.</p>
<p>Theoretically, assuming a correct parsing of a perl file, all null statements are superfluous and should be able to be removed without damage to the file.</p>
<p>But don't do that, in case PPI has parsed something wrong.</p> <h3>PPI::Statement::UnmatchedBrace</h3>
<p>Because PPI is intended for use when parsing incorrect or incomplete code, the problem arises of what to do with a stray closing brace.</p>
<p>Rather than die, it is allocated its own &quot;unmatched brace&quot; statement, which really means &quot;unmatched closing brace&quot;. An unmatched open brace at the end of a file would become a structure with no contents and no closing brace.</p>
<p>If the document loaded is intended to be correct and valid, finding a PPI::Statement::UnmatchedBrace in the PDOM is generally indicative of a misparse.</p> <h3>PPI::Statement::Unknown</h3>
<p>This is used temporarily mid-parsing to hold statements for which the lexer cannot yet determine what class it should be, usually because there are insufficient clues, or it might be more than one thing.</p>
<p>You should never encounter these in a fully parsed PDOM tree.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement&quot; itself has very few methods. Most of the time, you will be working with the more generic PPI::Element or PPI::Node methods, or one of the methods that are subclass-specific.</p> <h3>label</h3>
<p>One factor common to most statements is their ability to be labeled.</p>
<p>The &quot;label&quot; method returns the label for a statement, if one has been defined, but without the trailing colon. Take the following example</p>

<pre>  MYLABEL: while ( 1 .. 10 ) { last MYLABEL if $_ &gt; 5 }
</pre>
<p>For the above statement, the &quot;label&quot; method would return 'MYLABEL'.</p>
<p>Returns false if the statement does not have a label.</p> <h3>specialized</h3>
<p>Answer whether this is a plain statement or one that has more significance.</p>
<p>Returns true if the statement is a subclass of this one, false otherwise.</p> <h3>stable</h3>
<p>Much like the PPI::Document method of the same name, the -&gt;stable method converts a statement to source and back again, to determine if a modified statement is still legal, and won't be interpreted in a different way.</p>
<p>Returns true if the statement is stable, false if not, or &quot;undef&quot; on error.</p> <h2>TO DO</h2>
<p>- Complete, freeze and document the remaining classes</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
