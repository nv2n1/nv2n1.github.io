---
title: "PPI::Token::End(3)"
name: "ppi-token-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-end/"
description: "PPI::Token::End – Completely useless content after the __END__ tag"
---

<p>PPI::Token::End – Completely useless content after the __END__ tag</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::End
  isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>If you've read PPI::Token::Whitespace, you should understand by now the concept of documents &quot;floating in a sea of PPI::Token::Whitespace&quot;.</p>
<p>Well it doesn't after the __END__ tag.</p>
<p>Once you __END__, it's all over. Anything after that tag isn't even fit to be called whitespace. It just simply doesn't exist as far as perl (the interpreter) is concerned.</p>
<p>That's not to say there isn't useful content. Most often people use the __END__ tag to hide POD content, so that perl never has to see it, and presumably providing some small speed up.</p>
<p>That's fine. PPI likes POD. Any POD after the __END__ tag is parsed into valid PPI::Token::Pod tags as normal. <b>This</b> class, on the other hand, is for &quot;what's after __END__ when it isn't POD&quot;.</p>
<p>Basically, the completely worthless bits of the file :)</p> <h2>METHODS</h2>
<p>This class has no method beyond what is provided by its PPI::Token and PPI::Element parent classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
