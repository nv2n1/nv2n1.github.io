---
title: "Catmandu::Exporter::XML(3)"
name: "catmandu-exporter-xml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-xml/"
description: "Catmandu::Exporter::XML – serialize and export XML documents"
---

<p>Catmandu::Exporter::XML – serialize and export XML documents</p> <h2>DESCRIPTION</h2>
<p>This Catmandu::Exporter exports items serialized as XML. Serialization is implemented based on XML::Struct::Writer::Stream. By default, each item is written to STDOUT.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>attributes</dt> 
 
<dt>xmldecl</dt> 
 
<dt>encoding</dt> 
 
<dt>version</dt> 
 
<dt>standalone</dt> 
 
<dt>pretty</dt> 
<dd>These options are passed to XML::Struct::Writer. The target (option &quot;to&quot;) is based on Catmandu::Exporter's option &quot;fh&quot; or &quot;file&quot;.</dd> 
<dt>field</dt> 
<dd>Take XML from a given field of each item, e.g. field &quot;xml&quot; as following:  <pre>    { xml =&gt; [ root =&gt; { xmlns =&gt; 'http://example.org/' }, [ ... ] ] }
    </pre> </dd> 
<dt>directory</dt> 
<dd>Serialize to multiple files in a given directory.</dd> 
<dt>filename</dt> 
<dd>Field to take filenames from if option &quot;directory&quot; is set. Defaults to &quot;_id&quot;. The file extension &quot;.xml&quot; is appended unless given.</dd>
</dl>
