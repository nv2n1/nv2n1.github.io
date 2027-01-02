---
title: "MDOM::Token::Whitespace(3)"
name: "mdom-token-whitespace"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdom-token-whitespace/"
description: "MDOM::Token::Whitespace – Tokens representing ordinary white space"
---

<p>MDOM::Token::Whitespace – Tokens representing ordinary white space</p> <h2>INHERITANCE</h2>
<pre>  MDOM::Token::Whitespace
  isa MDOM::Token
      isa MDOM::Element
</pre> <h2>DESCRIPTION</h2>
<p>As a full &quot;round-trip&quot; parser, MDOM records every last byte in a file and ensure that it is included in the MDOM::Document object.</p>
<p>This even includes whitespace. In fact, Perl documents are seen as &quot;floating in a sea of whitespace&quot;, and thus any document will contain vast quantities of &quot;MDOM::Token::Whitespace&quot; objects.</p>
<p>For the most part, you shouldn't notice them. Or at least, you shouldn't <b>have</b> to notice them.</p>
<p>This means doing things like consistently using the &quot;S for significant&quot; series of MDOM::Node and MDOM::Element methods to do things.</p>
<p>If you want the nth child element, you should be using &quot;schild&quot; rather than &quot;child&quot;, and likewise &quot;snext_sibling&quot;, &quot;sprevious_sibling&quot;, and so on and so forth.</p> <h2>METHODS</h2>
<p>Again, for the most part you should really <b>not</b> need to do anything very significant with whitespace.</p>
<p>But there are a couple of convenience methods provided, beyond those provided by the parent MDOM::Token and MDOM::Element classes.</p> <h3>null</h3>
<p>Because MDOM sees documents as sitting on a sort of substrate made of whitespace, there are a couple of corner cases that get particularly nasty if they don't find whitespace in certain places.</p>
<p>Imagine walking down the beach to go into the ocean, and then quite unexpectedly falling off the side of the planet. Well it's somewhat equivalent to that, including the whole screaming death bit.</p>
<p>The &quot;null&quot; method is a convenience provided to get some internals out of some of these corner cases.</p>
<p>Specifically it create a whitespace token that represents nothing, or at least the null string ''. It's a handy way to have some &quot;whitespace&quot; right where you need it, without having to have any actual characters.</p> <h3>tidy</h3>
<p>&quot;tidy&quot; is a convenience method for removing unneeded whitespace.</p>
<p>Specifically, it removes any whitespace from the end of a line.</p>
<p>Note that this <b>doesn't</b> include POD, where you may well need to keep certain types of whitespace. The entire POD chunk lives in its own MDOM::Token::Pod object.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2006 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
