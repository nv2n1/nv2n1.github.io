---
title: "PPI::Token::QuoteLike::Regexp(3)"
name: "ppi-token-quotelike-regexp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-quotelike-regexp/"
description: "PPI::Token::QuoteLike::Regexp – Regexp constructor quote-like operator"
---

<p>PPI::Token::QuoteLike::Regexp – Regexp constructor quote-like operator</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::QuoteLike::Regexp
  isa PPI::Token::QuoteLike
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;PPI::Token::QuoteLike::Regexp&quot; object represents the quote-like operator used to construct anonymous Regexp objects, as follows.</p>

<pre>  # Create a Regexp object for a module filename
  my $module = qr/\.pm$/;
</pre> <h2>METHODS</h2>
<p>The following methods are provided by this class, beyond those provided by the parent PPI::Token::QuoteLike, PPI::Token and PPI::Element classes.</p> <h3>get_match_string</h3>
<p>The &quot;get_match_string&quot; method returns the portion of the string that will be compiled into the match portion of the regexp.</p> <h3>get_substitute_string</h3>
<p>The &quot;get_substitute_string&quot; method always returns &quot;undef&quot;, since the &quot;qr{}&quot; construction provides no substitution string. This method is provided for orthogonality with &quot;PPI::Token::Regexp&quot;.</p> <h3>get_modifiers</h3>
<p>The &quot;get_modifiers&quot; method returns the modifiers that will be compiled into the regexp.</p> <h3>get_delimiters</h3>
<p>The &quot;get_delimiters&quot; method returns the delimiters of the string as an array. The first and only element is the delimiters of the string to be compiled into a match string.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
