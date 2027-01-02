---
title: "Biblio::Citation::Parser(3)"
name: "biblio-citation-parser"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-citation-parser/"
description: "Biblio::Citation::Parser – citation parsing framework"
---

<p>Biblio::Citation::Parser – citation parsing framework</p> <h2>DESCRIPTION</h2>
<p>Biblio::Citation::Parser provides generic methods for reference parsers. This class should not be used directly, but rather be overridden by specific parsers. Parsers that extend the Parser class must provide at least the two methods defined here to ensure compatibility.</p> <h2>METHODS</h2>
<dl> 
<dt>$cite_parser = Biblio::Citation::Parser-&gt;<b>new()</b></dt> 
<dd>The <b>new()</b> method creates a new parser instance.</dd> 
<dt>$metadata = $parser-&gt;parse($reference)</dt> 
<dd>The <b>parse()</b> method takes a reference and returns the extracted metadata.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mike Jewell &lt;moj@ecs.soton.ac.uk&gt;</p>
