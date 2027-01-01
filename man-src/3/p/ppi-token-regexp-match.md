---
title: "PPI::Token::Regexp::Match(3)"
name: "ppi-token-regexp-match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-regexp-match/"
description: "PPI::Token::Regexp::Match – A standard pattern match regex"
---

<p>PPI::Token::Regexp::Match – A standard pattern match regex</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Regexp::Match
  isa PPI::Token::Regexp
      isa PPI::Token
          isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  $text =~ m/match regexp/;
  $text =~ /match regexp/;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;PPI::Token::Regexp::Match&quot; object represents a single match regular expression. Just to be doubly clear, here are things that are and <b>aren't</b> considered a match regexp.</p>

<pre>  # Is a match regexp
  /This is a match regexp/;
  m/Old McDonald had a farm/eieio;
  
  # These are NOT match regexp
  qr/This is a regexp quote-like operator/;
  s/This is a/replace regexp/;
</pre> <h2>METHODS</h2>
<p>There are no methods available for &quot;PPI::Token::Regexp::Match&quot; beyond those provided by the parent PPI::Token::Regexp, PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
