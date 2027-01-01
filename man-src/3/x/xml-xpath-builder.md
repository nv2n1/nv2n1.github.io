---
title: "XML::XPath::Builder(3)"
name: "xml-xpath-builder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-builder/"
description: "XML::XPath::Builder – SAX handler for building an XPath tree"
---

<p>XML::XPath::Builder – SAX handler for building an XPath tree</p> <h2>SYNOPSIS</h2>
<pre><code> use AnySAXParser;
 use XML::XPath::Builder;
 $builder = XML::XPath::Builder-&gt;new();
 $parser = AnySAXParser-&gt;new( Handler =&gt; $builder );
 $root_node = $parser-&gt;parse( Source =&gt; [SOURCE] );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::XPath::Builder&quot; is a SAX handler for building an XML::XPath tree.</p>
<p>&quot;XML::XPath::Builder&quot; is used by creating a new instance of &quot;XML::XPath::Builder&quot; and providing it as the Handler for a SAX parser. Calling `parse()' on the SAX parser will return the root node of the tree built from that parse.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod, &lt;ken@bitsko.slc.ut.us&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::XPath</b>(3)</p>
<p>PerlSAX.pod in libxml-perl</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
