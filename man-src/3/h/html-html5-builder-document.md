---
title: "HTML::HTML5::Builder::Document(3)"
name: "html-html5-builder-document"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-builder-document/"
description: "HTML::HTML5::Builder::Document – pretty trivial subclass of XML::LibXML::Document"
---

<p>HTML::HTML5::Builder::Document – pretty trivial subclass of XML::LibXML::Document</p> <h2>DESCRIPTION</h2>
<p>HTML::HTML5::Builder::html() returns an &quot;HTML::HTML5::Builder::Document&quot; object. This inherits from &quot;XML::LibXML::Document&quot;, but overloads stringification using &quot;HTML::HTML5::Writer&quot;.</p>
<p>A non-exhaustive list of interesting methods provided by &quot;HTML::HTML5::Builder::Document&quot; objects:</p>
<dl> 
<dt>&quot;toString&quot; - outputs XML</dt> 
 
<dt>&quot;toStringHTML&quot; - outputs HTML</dt> 
 
<dt>&quot;documentElement&quot; - returns the root element as an &quot;XML::LibXML::Element&quot;</dt> 
 
<dt>&quot;findnodes&quot; - search using XPath</dt> 

</dl> <h2>SEE ALSO</h2>
<p>HTML::HTML5::Builder, XML::LibXML::Document.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2011 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
