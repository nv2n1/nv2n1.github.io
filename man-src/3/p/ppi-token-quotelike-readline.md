---
title: "PPI::Token::QuoteLike::Readline(3)"
name: "ppi-token-quotelike-readline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-quotelike-readline/"
description: "PPI::Token::QuoteLike::Readline – The readline quote-like operator"
---

<p>PPI::Token::QuoteLike::Readline – The readline quote-like operator</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::QuoteLike::Readline
  isa PPI::Token::QuoteLike
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;readline&quot; quote-like operator is used to read either a single line from a file, or all the lines from a file, as follows.</p>

<pre>  # Read in a single line
  $line = &lt;FILE&gt;;
  
  # From a scalar handle
  $line = &lt;$filehandle&gt;;
  
  # Read all the lines
  @lines = &lt;FILE&gt;;
</pre> <h2>METHODS</h2>
<p>There are no methods available for &quot;PPI::Token::QuoteLike::Readline&quot; beyond those provided by the parent PPI::Token::QuoteLike, PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
