---
title: "Catmandu::Fix::xml_read(3)"
name: "catmandu-fix-xml_read"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-xml_read/"
description: "Catmandu::Fix::xml_read – parse XML to MicroXML"
---

<p>Catmandu::Fix::xml_read – parse XML to MicroXML</p> <h2>SYNOPSIS</h2>
<pre><code>  # parse XML string given in field 'xml' 
  xml_read(xml)
  xml_read(xml, simple: 1)
  xml_read(xml, attributes: 0)</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix parses XML strings into MicroXML or simple XML with XML::Struct.</p> <h2>CONFIGURATION</h2>
<p>Parsing can be configured with the following options of XML::Struct::Reader:</p>
<dl> 
<dt>attributes</dt> 
<dd>Include XML attributes (enabled by default)</dd> 
<dt>ns</dt> 
<dd>Define processing of XML namespaces (&quot;keep&quot; by default)</dd> 
<dt>whitespace</dt> 
<dd>Include ignorable whitespace as text elements (disabled by default)</dd> 
<dt>simple</dt> 
<dd>Convert to simple key-value structure, as known from XML::Simple</dd> 
<dt>root</dt> 
<dd>Keep (and possibly rename) root element when converting to &quot;simple&quot; form</dd> 
<dt>depth</dt> 
<dd>Only transform to a given depth with option &quot;simple&quot;</dd> 
<dt>path</dt> 
<dd>Parse only given elements (and all of its child elements) and return as array. For instance &quot;path =&gt; &quot;p&quot;&quot; in an XHTML document would return a list of parsed paragraphs (&quot;&lt;p&gt;...&lt;/p&gt;&quot;). This option overrides option &quot;root&quot;.</dd> 
<dt>content</dt> 
<dd>Name of text content when converting to &quot;simple&quot; form</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::xml_write, Catmandu::Fix::xml_simple Catmandu::Fix::xml_transform</p>
