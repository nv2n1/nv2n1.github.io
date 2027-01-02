---
title: "Catmandu::Fix::xml_write(3)"
name: "catmandu-fix-xml_write"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-xml_write/"
description: "Catmandu::Fix::xml_write – serialize XML"
---

<p>Catmandu::Fix::xml_write – serialize XML</p> <h2>SYNOPSIS</h2>
<pre><code>  # serialize XML structure given in field 'xml' 
  xml_write(xml)
  xml_write(xml, pretty: 1)</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix serializes XML documents (given in MicroXML form as used by XML::Struct or as instance of XML::LibXML::Document). In short, this is a wrapper around XML::Struct::Writer.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>attributes</dt> 
<dd>Set to false to not expect attribute hashes in the XML structure.</dd> 
<dt>pretty</dt> 
<dd>Pretty-print XML if set to 1.</dd> 
<dt>xmldecl</dt> 
 
<dt>version</dt> 
 
<dt>encoding</dt> 
 
<dt>standalone</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::xml_read</p>
