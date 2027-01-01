---
title: "PPI::Token::Number::Binary(3)"
name: "ppi-token-number-binary"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-number-binary/"
description: "PPI::Token::Number::Binary – Token class for a binary number"
---

<p>PPI::Token::Number::Binary – Token class for a binary number</p> <h2>SYNOPSIS</h2>
<pre><code>  $n = 0b1110011;  # binary integer</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Token::Number::Binary
  isa PPI::Token::Number
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Number::Binary&quot; class is used for tokens that represent base-2 numbers.</p> <h2>METHODS</h2> <h3>base</h3>
<p>Returns the base for the number: 2.</p> <h3>literal</h3>
<p>Return the numeric value of this token.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
