---
title: "PPI::Token::Quote::Double(3)"
name: "ppi-token-quote-double"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-quote-double/"
description: "PPI::Token::Quote::Double – A standard \"double quote\" token"
---

<p>PPI::Token::Quote::Double – A standard &quot;double quote&quot; token</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Quote::Double
  isa PPI::Token::Quote
      isa PPI::Token
          isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;PPI::Token::Quote::Double&quot; object represents a double-quoted interpolating string.</p>
<p>The string is treated as a single entity, PPI will not try to understand what is in the string during the parsing process.</p> <h2>METHODS</h2>
<p>There are several methods available for &quot;PPI::Token::Quote::Double&quot;, beyond those provided by the parent PPI::Token::Quote, PPI::Token and PPI::Element classes.</p> <h3>interpolations</h3>
<p>The interpolations method checks to see if the double quote actually contains any interpolated variables.</p>
<p>Returns true if the string contains interpolations, or false if not.</p> <h3>simplify</h3>
<p>For various reasons, some people find themselves compelled to have their code in the simplest form possible.</p>
<p>The &quot;simplify&quot; method will, if possible, modify a simple double-quoted string token in place, turning it into the equivalent single-quoted string. If the token is modified, it is reblessed into the PPI::Token::Quote::Single package.</p>
<p>Because the length of the content is not changed, there is no need to call the document's &quot;flush_locations&quot; method.</p>
<p>The object itself is returned as a convenience.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
