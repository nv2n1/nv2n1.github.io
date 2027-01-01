---
title: "PPI::Token::Operator(3)"
name: "ppi-token-operator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-operator/"
description: "PPI::Token::Operator – Token class for operators"
---

<p>PPI::Token::Operator – Token class for operators</p> <h2>INHERITANCE</h2>
<pre>  PPI::Token::Operator
  isa PPI::Token
      isa PPI::Element
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # This is the list of valid operators
  ++   --   **   !    ~    +    -
  =~   !~   *    /    %    x
  &lt;&lt;   &gt;&gt;   lt   gt   le   ge   cmp  ~~
  ==   !=   &lt;=&gt;  .    ..   ...  ,
  &amp;    |    ^    &amp;&amp;   ||   //
  ?    :    **=  +=   -=   .=   *=   /=
  %=   x=   &amp;=   |=   ^=   &lt;&lt;=  &gt;&gt;=  &amp;&amp;=
  ||=  //=  &lt;    &gt;    &lt;=   &gt;=   &lt;&gt;   =&gt;   -&gt;
  and  or   xor  not  eq   ne   &lt;&lt;&gt;&gt;</code></pre><h2>DESCRIPTION</h2>
<p>All operators in PPI are created as &quot;PPI::Token::Operator&quot; objects, including the ones that may superficially look like a PPI::Token::Word object.</p> <h2>METHODS</h2>
<p>There are no additional methods beyond those provided by the parent PPI::Token and PPI::Element classes.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
