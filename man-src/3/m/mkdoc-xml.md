---
title: "MKDoc::XML(3)"
name: "mkdoc-xml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml/"
description: "MKDoc::XML – The MKDoc XML Toolkit"
---

<p>MKDoc::XML – The MKDoc XML Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>This is an article, not a module.</code></pre><h2>SUMMARY</h2>
<p>MKDoc is a web content management system written in Perl which focuses on standards compliance, accessiblity and usability issues, and multi-lingual websites.</p>
<p>At MKDoc Ltd we have decided to gradually break up our existing commercial software into a collection of completely independent, well-documented, well-tested open-source CPAN modules.</p>
<p>Ultimately we want MKDoc code to be a coherent collection of module distributions, yet each distribution should be usable and useful in itself.</p>
<p>MKDoc::XML is part of this effort.</p>
<p>You could help us and turn some of MKDoc's code into a CPAN module. You can take a look at the existing code at http://download.mkdoc.org/.</p>
<p>If you are interested in some functionality which you would like to see as a standalone CPAN module, send an email to &lt;mkdoc-modules@lists.webarch.co.uk&gt;.</p> <h2>DISCLAIMER</h2>
<dl> 
<dt><b>MKDoc::XML is a low level XML library.</b></dt> 
 
<dt>MKDoc::XML::* modules do not make sure your XML is well-formed.</dt> 
 
<dt>MKDoc::XML::* modules can be used to work with somehow broken XML.</dt> 
 
<dt>MKDoc::XML::* modules should not be used as high-level parsers with general purpose XML unless you know what you're doing.</dt> 

</dl> <h2>WHAT'S IN THE BOX</h2> <h3>XML tokenizer</h3>
<p>MKDoc::XML::Tokenizer splits your XML / XHTML files into a list of MKDoc::XML::Token objects using a single regex.</p> <h3>XML tree builder</h3>
<p>MKDoc::XML::TreeBuilder sits on top of MKDoc::XML::Tokenizer and builds parsed trees out of your XML / XHTML data.</p> <h3>XML stripper</h3>
<p>MKDoc::XML::Stripper objects removes unwanted markup from your XML / HTML data. Useful to remove all those nasty presentational tags or 'style' attributes from your XHTML data for example.</p> <h3>XML tagger</h3>
<p>MKDoc::XML::Tagger module matches expressions in XML / XHTML documents and tag them appropriately. For example, you could automatically hyperlink certain glossary words or add &lt;abbr&gt; tags based on a dictionary of abbreviations and acronyms.</p> <h3>XML entity decoder</h3>
<p>MKDoc::XML::Decode is a pluggable, configurable entity expander module which currently supports html entities, numerical entities and basic xml entities.</p> <h3>XML entity encoder</h3>
<p>MKDoc::XML::Encode does the exact reverse operation as MKDoc::XML::Decode.</p> <h3>XML Dumper</h3>
<p>MKDoc::XML::Dumper serializes arbitrarily complex perl structures into XML strings. It is also able of doing the reverse operation, i.e. deserializing an XML string into a perl structure.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<pre>  Petal: http://search.cpan.org/dist/Petal/
  MKDoc: http://www.mkdoc.com/
</pre>
<p>Help us open-source MKDoc. Join the mkdoc-modules mailing list:</p>

<pre>  mkdoc-modules@lists.webarch.co.uk
</pre>
