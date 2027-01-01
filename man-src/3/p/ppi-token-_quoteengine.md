---
title: "PPI::Token::_QuoteEngine(3)"
name: "ppi-token-_quoteengine"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-token-_quoteengine/"
description: "PPI::Token::_QuoteEngine – The PPI Quote Engine"
---

<p>PPI::Token::_QuoteEngine – The PPI Quote Engine</p> <h2>DESCRIPTION</h2>
<p>The &quot;PPI::Token::_QuoteEngine&quot; package is designed hold functionality for processing quotes and quote like operators, including regexes. These have special requirements in parsing.</p>
<p>The &quot;PPI::Token::_QuoteEngine&quot; package itself provides various parsing methods, which the PPI::Token::Quote, PPI::Token::QuoteLike and PPI::Token::Regexp can inherit from. In this sense, it serves as a base class.</p> <h3>Using this class</h3>
<p><i>(Refers only to internal uses. This class does not provide a</i> <i>public interface)</i></p>
<p>To use these, you should initialize them as normal '$Class-&gt;new', and then call the 'fill' method, which will cause the specialised parser to scan forwards and parse the quote to its end point.</p>
<p>If -&gt;fill returns true, finalise the token.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
