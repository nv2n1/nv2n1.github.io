---
title: "PPI::Token::Cast(3)"
name: "ppi-token-cast"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-cast/"
description: "PPI::Token::Cast – A prefix which forces a value into a different context"
---

<p>PPI::Token::Cast – A prefix which forces a value into a different context</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Cast
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;cast&quot; in PPI terms is one of more characters used as a prefix which force a value into a different class or context.</p>
<p>This includes referencing, dereferencing, and a few other minor cases.</p>
<p>For expressions such as @$foo or &quot;@{ $foo{bar} }&quot; the &quot;@&quot; in both cases represents a cast. In this case, an array dereference.</p> <h2>METHODS</h2>
<p>There are no additional methods beyond those provided by the parent PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
