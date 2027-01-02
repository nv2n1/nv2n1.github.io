---
title: "XML::Struct::Writer(3)"
name: "xml-struct-writer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-struct-writer/"
description: "XML::Struct::Writer – Write XML data structures to XML streams"
---

<p>XML::Struct::Writer – Write XML data structures to XML streams</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Struct::Writer;
    # serialize
    XML::Struct::Writer-&gt;new(
        to =&gt; \*STDOUT,
        attributes =&gt; 0,
        pretty =&gt; 1,
    )-&gt;write( [
        doc =&gt; [ 
            [ name =&gt; [ "alice" ] ],
            [ name =&gt; [ "bob" ] ],
        ] 
    ] );
    # &lt;?xml version="1.0" encoding="UTF-8"?&gt;
    # &lt;doc&gt;
    #  &lt;name&gt;alice&lt;/name&gt;
    #  &lt;name&gt;bob&lt;/name&gt;
    # &lt;/doc&gt;
    # create DOM
    my $xml = XML::Struct::Writer-&gt;new-&gt;write( [
        greet =&gt; { }, [
            "Hello, ",
            [ emph =&gt; { color =&gt; "blue" } , [ "World" ] ],
            "!"
        ]
    ] ); 
    $xml-&gt;toFile("greet.xml");
    # &lt;?xml version="1.0" encoding="UTF-8"?&gt;
    # &lt;greet&gt;Hello, &lt;emph color="blue"&gt;World&lt;/emph&gt;!&lt;/greet&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module writes an XML document, given as XML::Struct data structure, as stream of &quot;SAX EVENTS&quot;. The default handler receives these events with XML::LibXML::SAX::Builder to build a DOM tree which can then be used to serialize the XML document as string. The writer can also be used to directly serialize XML with XML::Struct::Writer::Stream.</p>
<p>XML::Struct provides the shortcut function &quot;writeXML&quot; to this module.</p>
<p>XML elements can be passed in any of these forms and its combinations:</p>

<pre>    # MicroXML:
     [ $name =&gt; \%attributes, \@children ]
     [ $name =&gt; \%attributes ]
     [ $name ] 
    # lax MicroXML also:
     [ $name =&gt; \@children ]
    # SimpleXML:
     { $name =&gt; \@children, $name =&gt; $content,  ... }
</pre> <h2>CONFIGURATION</h2>
<p>A XML::Struct::Writer can be configured with the following options:</p>
<dl> 
<dt>to</dt> 
<dd>Filename, IO::Handle, string reference, or other kind of stream to directly serialize XML to with XML::Struct::Writer::Stream. This option is ignored if &quot;handler&quot; is explicitly set.</dd> 
<dt>handler</dt> 
<dd>A SAX handler to send &quot;SAX EVENTS&quot; to. If neither this option nor &quot;to&quot; is explicitly set, an instance of XML::LibXML::SAX::Builder is used to build a DOM.</dd> 
<dt>attributes</dt> 
<dd>Ignore XML attributes if set to false. Set to true by default.</dd> 
<dt>xmldecl</dt> 
<dd>Include XML declaration on serialization. Enabled by default.</dd> 
<dt>encoding</dt> 
<dd>An encoding (for handlers that support an explicit encoding). Set to UTF-8 by default.</dd> 
<dt>version</dt> 
<dd>The XML version. Set to 1.0 by default.</dd> 
<dt>standalone</dt> 
<dd>Add standalone flag in the XML declaration.</dd> 
<dt>pretty</dt> 
<dd>Pretty-print XML. Disabled by default.</dd>
</dl> <h2>METHODS</h2> <h3>write( $root [, $name ] ) == writeDocument( $root [, $name ] )</h3>
<p>Write an XML document, given as array reference (lax MicroXML), hash reference (SimpleXML), or both mixed. If given as hash reference, the name of a root tag can be chosen or it is set to &quot;root&quot;. This method is basically equivalent to:</p>

<pre>    $writer-&gt;writeStart;
    $writer-&gt;writeElement(
        $writer-&gt;microXML($root, $name // 'root')
    );
    $writer-&gt;writeEnd;
    $writer-&gt;result if $writer-&gt;can('result');
</pre>
<p>The remaining methods expect XML in MicroXML format only.</p> <h3>writeElement( $element [, @more_elements ] )</h3>
<p>Write one or more XML elements and their child elements to the handler.</p> <h3>writeStart( [ $root [, $name ] ] )</h3>
<p>Call the handler's &quot;start_document&quot; and &quot;xml_decl&quot; methods. An optional root element can be passed, so &quot;$writer-&gt;writeStart($root)&quot; is equivalent to:</p>

<pre>    $writer-&gt;writeStart;
    $writer-&gt;writeStartElement($root);
</pre> <h3>writeStartElement( $element )</h3>
<p>Directly call the handler's &quot;start_element&quot; method.</p> <h3>writeEndElement( $element )</h3>
<p>Directly call the handler's &quot;end_element&quot; method.</p> <h3>writeCharacters( $string )</h3>
<p>Directy call the handler's &quot;characters&quot; method.</p> <h3>writeEnd( [ $root ] )</h3>
<p>Directly call the handler's &quot;end_document&quot; method. An optional root element can be passed, so &quot;$writer-&gt;writeEnd($root)&quot; is equivalent to:</p>

<pre>    $writer-&gt;writeEndElement($root);
    $writer-&gt;writeEnd;
</pre> <h3>microXML( $element [, $name ] )</h3>
<p>Convert an XML element, given as array reference (lax MicroXML) or as hash reference (SimpleXML) to a list of MicroXML elements and optionally remove attributes. Does not affect child elements.</p> <h2>SAX EVENTS</h2>
<p>A SAX handler, set with option &quot;handler&quot;, is expected to implement the following methods (two of them are optional):</p>
<dl> 
<dt>xml_decl( { Version =&gt; $version, Encoding =&gt; $encoding } )</dt> 
<dd>Optionally called once at the start of an XML document, if the handler supports this method.</dd> 
<dt><b>start_document()</b></dt> 
<dd>Called once at the start of an XML document.</dd> 
<dt>start_element( { Name =&gt; $name, Attributes =&gt; \%attributes } )</dt> 
<dd>Called at the start of an XML element to emit an XML start tag.</dd> 
<dt>end_element( { Name =&gt; $name } )</dt> 
<dd>Called at the end of an XML element to emit an XML end tag.</dd> 
<dt>characters( { Data =&gt; $characters } )</dt> 
<dd>Called for character data. Character entities and CDATA section are expanded to strings.</dd> 
<dt><b>end_document()</b></dt> 
<dd>Called once at the end of an XML document.</dd> 
<dt><b>result()</b></dt> 
<dd>Optionally called at the end of &quot;write&quot;/&quot;writeDocument&quot; to return a value from this methods. Handlers do not need to implement this method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Using a streaming SAX handler, such as XML::SAX::Writer, XML::Genx::SAXWriter, XML::Handler::YAWriter, and possibly XML::Writer should be more performant for serialization. Examples of other modules that receive SAX events include XML::STX, XML::SAX::SimpleDispatcher, and XML::SAX::Machines,</p>
