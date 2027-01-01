---
title: "PPI::Statement::End(3)"
name: "ppi-statement-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-end/"
description: "PPI::Statement::End – Content after the __END__ of a module"
---

<p>PPI::Statement::End – Content after the __END__ of a module</p> <h2>SYNOPSIS</h2>
<pre><code>  # This is normal content
  
  __END__
  
  This is part of a PPI::Statement::End statement
  
  =pod
  
  This is not part of the ::End statement, it's POD
  
  =cut
  
  This is another PPI::Statement::End statement</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::End
  isa PPI::Statement
      isa PPI::Node
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Statement::End&quot; is a utility class designed to serve as a contained for all of the content after the __END__ tag in a file.</p>
<p>It doesn't cover the ENTIRE of the __END__ section, and can be interspersed with PPI::Token::Pod tokens.</p> <h2>METHODS</h2>
<p>&quot;PPI::Statement::End&quot; has no additional methods beyond the default ones provided by PPI::Statement, PPI::Node and PPI::Element.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
