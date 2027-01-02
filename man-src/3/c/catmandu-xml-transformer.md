---
title: "Catmandu::XML::Transformer(3)"
name: "catmandu-xml-transformer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-xml-transformer/"
description: "Catmandu::XML::Transformer – Utility module for XML/XSLT processing"
---

<p>Catmandu::XML::Transformer – Utility module for XML/XSLT processing</p> <h2>SYNOPISIS</h2>
<pre>    $transformer = Catamandu::XML::Transformer-&gt;new( stylesheet =&gt; 'file.xsl' );
    $xml_string = $transformer-&gt;transform( $xml_string ); # SCALAR
    $xml_dom    = $transformer-&gt;transform( $xml_dom );    # XML::LibXML::Document
    $xml_struct = $transformer-&gt;transform( $xml_struct ); # ARRAY reference
    $xml_simple = $transformer-&gt;transform( $xml_simple ); # HASH reference
    $transformer = Catamandu::XML::Transformer-&gt;new( output_format =&gt; 'string' );
    $xml_string  = $transformer-&gt;transform( $xml );       # any XML to SCALAR
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>stylesheet</dt> 
<dd>Zero or more XSLT files given as comma-separated list of files or array reference with multiple files to apply as transformation pipeline. Files are parsed once on instantiation of the Catmandu::XML::Transformer object.</dd> 
<dt>output_format</dt> 
<dd>Expected output format &quot;dom&quot;, &quot;string&quot;, &quot;struct&quot;, &quot;simple&quot;. By default the input format triggers the output format. If the last stylesheet has text output (&quot;&lt;xsl:output method=&quot;text&quot;/&gt;&quot;) then output format is automatically set to &quot;string&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>stylesheet()</b></dt> 
<dd>Returns an array reference of XSLT filenames used as transformation pipeline.</dd> 
<dt><b>output_format()</b></dt> 
<dd>Returns the output format or &quot;undef&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Struct</p>
