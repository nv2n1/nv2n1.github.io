---
title: "PPI::Token::DashedWord(3)"
name: "ppi-token-dashedword"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-dashedword/"
description: "PPI::Token::DashedWord – A dashed bareword token"
---

<p>PPI::Token::DashedWord – A dashed bareword token</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::DashedWord
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;dashed bareword&quot; token represents literal values like &quot;-foo&quot;.</p>
<p>NOTE: this class is currently unused. All tokens that should be PPI::Token::DashedWords are just normal PPI::Token::Word instead. That actually makes sense, since there really is nothing special about this class except that dashed words cannot be subroutine names or keywords. As such, this class may be removed from PPI in the future.</p> <h2>METHODS</h2> <h3>literal</h3>
<p>Returns the value of the dashed word as a string. This differs from &quot;content&quot; because &quot;-Foo'Bar&quot; expands to &quot;-Foo::Bar&quot;.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
