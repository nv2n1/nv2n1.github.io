---
title: "PPI::Token::Number::Exp(3)"
name: "ppi-token-number-exp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-number-exp/"
description: "PPI::Token::Number::Exp – Token class for an exponential notation number"
---

<p>PPI::Token::Number::Exp – Token class for an exponential notation number</p> <h2>SYNOPSIS</h2>
<pre><code>  $n = 1.0e-2;
  $n = 1e+2;</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Token::Number::Exp
  isa PPI::Token::Number::Float
      isa PPI::Token::Number
          isa PPI::Token
              isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Number::Exp&quot; class is used for tokens that represent floating point numbers with exponential notation.</p> <h2>METHODS</h2> <h3>literal</h3>
<p>Return the numeric value of this token.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
