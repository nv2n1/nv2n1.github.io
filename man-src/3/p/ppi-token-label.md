---
title: "PPI::Token::Label(3)"
name: "ppi-token-label"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-label/"
description: "PPI::Token::Label – Token class for a statement label"
---

<p>PPI::Token::Label – Token class for a statement label</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Label
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A label is an identifier attached to a line or statements, to allow for various types of flow control. For example, a loop might have a label attached so that a &quot;last&quot; or &quot;next&quot; flow control statement can be used from multiple levels below to reference the loop directly.</p> <h2>METHODS</h2>
<p>There are no additional methods beyond those provided by the parent PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
