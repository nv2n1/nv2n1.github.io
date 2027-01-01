---
title: "PPI::Token::Pod(3)"
name: "ppi-token-pod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-pod/"
description: "PPI::Token::Pod – Sections of POD in Perl documents"
---

<p>PPI::Token::Pod – Sections of POD in Perl documents</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Pod
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A single &quot;PPI::Token::Pod&quot; object represents a complete section of POD documentation within a Perl document.</p> <h2>METHODS</h2>
<p>This class provides some additional methods beyond those provided by its PPI::Token and PPI::Element parent classes.</p> <h3>merge @podtokens</h3>
<p>The &quot;merge&quot; constructor takes a number of &quot;PPI::Token::Pod&quot; objects, and returns a new object that represents one combined POD block with the content of all of them.</p>
<p>Returns a new &quot;PPI::Token::Pod&quot; object, or &quot;undef&quot; on error.</p> <h3>lines</h3>
<p>The &quot;lines&quot; method takes the string of POD and breaks it into lines, returning them as a list.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
