---
title: "PPI::Token::QuoteLike::Words(3)"
name: "ppi-token-quotelike-words"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-quotelike-words/"
description: "PPI::Token::QuoteLike::Words – Word list constructor quote-like operator"
---

<p>PPI::Token::QuoteLike::Words – Word list constructor quote-like operator</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::QuoteLike::Words
  isa PPI::Token::QuoteLike
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;PPI::Token::QuoteLike::Words&quot; object represents a quote-like operator that acts as a constructor for a list of words.</p>

<pre>  # Create a list for a significant chunk of the alphabet
  my @list = qw{a b c d e f g h i j k l};
</pre> <h2>METHODS</h2> <h3>literal</h3>
<p>Returns the words contained as a list. Note that this method does not check the context that the token is in; it always returns the list and not merely the last element if the token is in scalar context.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
