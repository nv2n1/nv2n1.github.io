---
title: "PPI::Token::Word(3)"
name: "ppi-token-word"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-word/"
description: "PPI::Token::Word – The generic \"word\" Token"
---

<p>PPI::Token::Word – The generic &quot;word&quot; Token</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Word
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;PPI::Token::Word&quot; object is a PPI-specific representation of several different types of word-like things, and is one of the most common Token classes found in typical documents.</p>
<p>Specifically, it includes not only barewords, but also any other valid Perl identifier including non-operator keywords and core functions, and any include &quot;::&quot; separators inside it, as long as it fits the format of a class, function, etc.</p> <h2>METHODS</h2>
<p>There are no methods available for &quot;PPI::Token::Word&quot; beyond those provided by its PPI::Token and PPI::Element parent classes.</p>
<p>We expect to add additional methods to help further resolve a Word as a function, method, etc over time. If you need such a thing right now, look at Perl::Critic::Utils.</p> <h3>literal</h3>
<p>Returns the value of the Word as a string. This assumes (often incorrectly) that the Word is a bareword and not a function, method, keyword, etc. This differs from &quot;content&quot; because &quot;Foo'Bar&quot; expands to &quot;Foo::Bar&quot;.</p> <h3>method_call</h3>
<p>Answers whether this is the name of a method in a method call. Returns true if yes, false if no, and nothing if unknown.</p> <h2>TO DO</h2>
<p>- Add &quot;function&quot;, &quot;method&quot; etc detector methods</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
