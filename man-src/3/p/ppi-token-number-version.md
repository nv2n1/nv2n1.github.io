---
title: "PPI::Token::Number::Version(3)"
name: "ppi-token-number-version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-number-version/"
description: "PPI::Token::Number::Version – Token class for a byte-packed number"
---

<p>PPI::Token::Number::Version – Token class for a byte-packed number</p> <h2>SYNOPSIS</h2>
<pre><code>  $n = 1.1.0;
  $n = 127.0.0.1;
  $n = 10_000.10_000.10_000;
  $n = v1.2.3.4</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Token::Number::Version
  isa PPI::Token::Number
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Number::Version&quot; class is used for tokens that have multiple decimal points. In truth, these aren't treated like numbers at all by Perl, but they look like numbers to a parser.</p> <h2>METHODS</h2> <h3>base</h3>
<p>Returns the base for the number: 256.</p> <h3>literal</h3>
<p>Return the numeric value of this token.</p> <h2>BUGS</h2>
<p>- Does not handle leading minus sign correctly. Should translate to a DashedWord. See &lt;http://perlmonks.org/?node_id=574573&gt;</p>

<pre>  -95.0.1.0  --&gt; &quot;-_\000\cA\000&quot;
  -96.0.1.0  --&gt; Argument &quot;`\0^A\0&quot; isn't numeric in negation (-)
</pre> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
