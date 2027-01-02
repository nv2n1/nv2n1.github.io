---
title: "Catmandu::XML(3)"
name: "catmandu-xml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-xml/"
description: "Catmandu::XML – modules for handling XML data within the Catmandu framework"
---

<p>Catmandu::XML – modules for handling XML data within the Catmandu framework</p> <h2>DESCRIPTION</h2>
<p>Catmandu::XML contains modules for handling XML data within the Catmandu framework. Parsing and serializing is based on XML::LibXML with XML::Struct. XSLT transormation is based on XML::LibXSLT.</p> <h2>MODULES</h2>
<dl> 
<dt>Catmandu::Importer::XML</dt> 
<dd>Import serialized XML documents as data structures.</dd> 
<dt>Catmandu::Exporter::XML</dt> 
<dd>Serialize data structures as XML documents.</dd> 
<dt>Catmandu::XML::Transformer</dt> 
<dd>Utility module for XML/XSLT processing.</dd> 
<dt>Catmandu::Fix::xml_read</dt> 
<dd>Fix function to parse XML to MicroXML as implemented by XML::Struct.</dd> 
<dt>Catmandu::Fix::xml_write</dt> 
<dd>Fix function to seralize XML.</dd> 
<dt>Catmandu::Fix::xml_simple</dt> 
<dd>Fix function to parse XML or convert MicroXML to simple form as known from XML::Simple.</dd> 
<dt>Catmandu::Fix::xml_transform</dt> 
<dd>Fix function to transform XML using XSLT stylesheets.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module requires the libraries &quot;libxml2&quot; and &quot;libxslt&quot;. For instance on Ubuntu Linux call &quot;sudo apt-get install libxslt-dev libxml2-dev&quot; before installation of Catmandu::XML.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Jakob Voss, 2014-</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
