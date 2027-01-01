---
title: "PPI::Statement::Unknown(3)"
name: "ppi-statement-unknown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-unknown/"
description: "PPI::Statement::Unknown – An unknown or transient statement"
---

<p>PPI::Statement::Unknown – An unknown or transient statement</p> <h2>INHERITANCE</h2>
<pre>  PPI::Statement::Unknown
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Statement::Unknown&quot; class is used primarily during the lexing process to hold elements that are known to be statement, but for which the exact &quot;type&quot; of statement is as yet unknown, and requires further tokens in order to resolve the correct type.</p>
<p>They should not exist in a fully parse <b>valid</b> document, and if any exists they indicate either a problem in Document, or possibly (by allowing it to get through unresolved) a bug in PPI::Lexer.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::Unknown&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
