---
title: "XML::Struct::Writer::Stream(3)"
name: "xml-struct-writer-stream"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-struct-writer-stream/"
description: "XML::Struct::Writer::Stream – simplified SAX handler to serialize (Micro)XML"
---

<p>XML::Struct::Writer::Stream – simplified SAX handler to serialize (Micro)XML</p> <h2>DESCRIPTION</h2>
<p>This class implements a simplfied SAX handler for stream-based serialization of XML. DTDs, comments, processing instructions and similar features not part of MicroXML are not supported.</p>
<p>The handler is written to reproduce the serialization of libxml.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>fh</dt> 
<dd>File handle or compatible object to write to (standard output by default).</dd> 
<dt>pretty</dt> 
<dd>Pretty-print XML if enabled.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See XML::SAX::Writer, XML::Genx::SAXWriter, and XML::Handler::YAWriter for more elaborated SAX writers and XML::Writer for a general XML writer, not based on SAX.</p>
