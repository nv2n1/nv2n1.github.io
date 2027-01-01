---
title: "PPI::Token::Number(3)"
name: "ppi-token-number"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-number/"
description: "PPI::Token::Number – Token class for a number"
---

<p>PPI::Token::Number – Token class for a number</p> <h2>SYNOPSIS</h2>
<pre><code>  $n = 1234;       # decimal integer
  $n = 0b1110011;  # binary integer
  $n = 01234;      # octal integer
  $n = 0x1234;     # hexadecimal integer
  $n = 12.34e-56;  # exponential notation ( currently not working )</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Token::Number
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Number&quot; class is used for tokens that represent numbers, in the various types that Perl supports.</p> <h2>METHODS</h2> <h3>base</h3>
<p>The &quot;base&quot; method is provided by all of the ::Number subclasses. This is 10 for decimal, 16 for hexadecimal, 2 for binary, etc.</p> <h3>literal</h3>
<p>Return the numeric value of this token.</p> <h2>CAVEATS</h2>
<p>Compared to Perl, the number tokenizer is too liberal about allowing underscores anywhere. For example, the following is a syntax error in Perl, but is allowed in PPI:</p>

<pre>   0_b10
</pre> <h2>TO DO</h2>
<p>- Treat v-strings as binary strings or barewords, not as &quot;base-256&quot; <br/> numbers</p>
<p>- Break out decimal integers into their own subclass?</p>
<p>- Implement <b>literal()</b></p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
