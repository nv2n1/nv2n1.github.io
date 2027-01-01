---
title: "PPI::Token::Prototype(3)"
name: "ppi-token-prototype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-prototype/"
description: "PPI::Token::Prototype – A subroutine prototype descriptor"
---

<p>PPI::Token::Prototype – A subroutine prototype descriptor</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Prototype
  isa PPI::Token::Quote::Literal
      isa PPI::Token::Quote
          isa PPI::Token
              isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  sub ($@) prototype;</code></pre><h2>DESCRIPTION</h2>
<p>Although it sort of looks like a list or condition, a subroutine prototype is a lot more like a string. Its job is to provide hints to the perl compiler on what type of arguments a particular subroutine expects, which the compiler uses to validate parameters at compile-time, and allows programmers to use the functions without explicit parameter parens.</p>
<p>Due to the rise of OO Perl coding, which ignores these prototypes, they are most often used to allow for constant-like things, and to &quot;extend&quot; the language and create things that act like keywords and core functions.</p>

<pre>  # Create something that acts like a constant
  sub MYCONSTANT () { 10 }
  
  # Create the &quot;any&quot; core-looking function
  sub any (&amp;@) { ... }
  
  if ( any { $_-&gt;cute } @babies ) {
        ...
  }
</pre> <h2>METHODS</h2>
<p>This class provides one additional method beyond those defined by the PPI::Token and PPI::Element parent classes.</p> <h3>prototype</h3>
<p>The &quot;prototype&quot; accessor returns the actual prototype pattern, stripped of flanking parens and of all whitespace. This mirrors the behavior of the Perl &quot;prototype&quot; builtin function.</p>
<p>Note that stripping parens and whitespace means that the return of &quot;prototype&quot; can be an empty string.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
