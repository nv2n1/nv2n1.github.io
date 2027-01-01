---
title: "PPI::Token::Symbol(3)"
name: "ppi-token-symbol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-symbol/"
description: "PPI::Token::Symbol – A token class for variables and other symbols"
---

<p>PPI::Token::Symbol – A token class for variables and other symbols</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Symbol
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::Symbol&quot; class is used to cover all tokens that represent variables and other things that start with a sigil.</p> <h2>METHODS</h2>
<p>This class has several methods beyond what is provided by its PPI::Token and PPI::Element parent classes.</p>
<p>Most methods are provided to help work out what the object is actually pointing at, rather than what it might appear to be pointing at.</p> <h3>canonical</h3>
<p>The &quot;canonical&quot; method returns a normalized, canonical version of the symbol.</p>
<p>For example, it converts &quot;$ ::foo'bar::baz&quot; to $main::foo::bar::baz.</p>
<p>This does not fully resolve the symbol, but merely removes syntax variations.</p> <h3>symbol</h3>
<p>The &quot;symbol&quot; method returns the ACTUAL symbol this token refers to.</p>
<p>A token of $foo might actually be referring to @foo, if it is found in the form $foo[1].</p>
<p>This method attempts to resolve these issues to determine the actual symbol.</p>
<p>Returns the symbol as a string.</p> <h3>raw_type</h3>
<p>The &quot;raw_type&quot; method returns the <b>apparent</b> type of the symbol in the form of its sigil.</p>
<p>Returns the sigil as a string.</p> <h3>symbol_type</h3>
<p>The &quot;symbol_type&quot; method returns the <b>actual</b> type of the symbol in the form of its sigil.</p>
<p>Returns the sigil as a string.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
