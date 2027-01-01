---
title: "PPI::Statement::UnmatchedBrace(3)"
name: "ppi-statement-unmatchedbrace"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-unmatchedbrace/"
description: "PPI::Statement::UnmatchedBrace – Isolated unmatched brace"
---

<p>PPI::Statement::UnmatchedBrace – Isolated unmatched brace</p> <h2>SYNOPSIS</h2>
<pre><code>  sub foo {
      1;
  }
  
  } # &lt;--- This is an unmatched brace</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::UnmatchedBrace
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Statement::UnmatchedBrace&quot; class is a miscellaneous utility class. Objects of this type should be rare, or not exist at all in normal valid PPI::Document objects.</p>
<p>It can be either a round ')', square ']' or curly '}' brace, this class does not distinguish. Objects of this type are only allocated at a structural level, not a lexical level (as they are lexically invalid anyway).</p>
<p>The presence of a &quot;PPI::Statement::UnmatchedBrace&quot; indicated a broken or invalid document. Or maybe a bug in PPI, but <b>far</b> more likely a broken Document. :)</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::UnmatchedBrace&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
