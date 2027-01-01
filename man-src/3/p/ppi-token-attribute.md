---
title: "PPI::Token::Attribute(3)"
name: "ppi-token-attribute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-attribute/"
description: "PPI::Token::Attribute – A token for a subroutine attribute"
---

<p>PPI::Token::Attribute – A token for a subroutine attribute</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Attribute
  isa PPI::Token
      isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>In Perl, attributes are a relatively recent addition to the language.</p>
<p>Given the code &quot; sub foo : bar(something) {} &quot;, the bar(something) part is the attribute.</p>
<p>A &quot;PPI::Token::Attribute&quot; token represents the entire of the attribute, as the braces and its contents are not parsed into the tree, and are treated by Perl (and thus by us) as a single string.</p> <h2>METHODS</h2>
<p>This class provides some additional methods beyond those provided by its PPI::Token and PPI::Element parent classes.</p> <h3>identifier</h3>
<p>The &quot;identifier&quot; attribute returns the identifier part of the attribute.</p>
<p>That is, for the attribute foo(bar), the &quot;identifier&quot; method would return &quot;foo&quot;.</p> <h3>parameters</h3>
<p>The &quot;parameters&quot; method returns the parameter string for the attribute.</p>
<p>That is, for the attribute foo(bar), the &quot;parameters&quot; method would return &quot;bar&quot;.</p>
<p>Returns the parameters as a string (including the null string '' for the case of an attribute such as foo().)</p>
<p>Returns &quot;undef&quot; if the attribute does not have parameters.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
