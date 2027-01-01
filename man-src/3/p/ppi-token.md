---
title: "PPI::Token(3)"
name: "ppi-token"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token/"
description: "PPI::Token – A single token of Perl source code"
---

<p>PPI::Token – A single token of Perl source code</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token
  isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>&quot;PPI::Token&quot; is the abstract base class for all Tokens. In PPI terms, a &quot;Token&quot; is a PPI::Element that directly represents bytes of source code.</p> <h2>METHODS</h2> <h3>set_content $string</h3>
<p>The &quot;set_content&quot; method allows you to set/change the string that the &quot;PPI::Token&quot; object represents.</p>
<p>Returns the string you set the Token to</p> <h3>add_content $string</h3>
<p>The &quot;add_content&quot; method allows you to add additional bytes of code to the end of the Token.</p>
<p>Returns the new full string after the bytes have been added.</p> <h3>length</h3>
<p>The &quot;length&quot; method returns the length of the string in a Token.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
