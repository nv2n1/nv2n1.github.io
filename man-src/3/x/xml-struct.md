---
title: "XML::Struct(3)"
name: "xml-struct"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-struct/"
description: "XML-Struct – Represent XML as data structure preserving element order"
---

<p>XML-Struct – Represent XML as data structure preserving element order</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Struct qw(readXML writeXML simpleXML);
    my $xml = readXML( "input.xml" );
    # [ root =&gt; { xmlns =&gt; 'http://example.org/' }, [ '!', [ x =&gt; {}, [42] ] ] ]
    my $doc = writeXML( $xml );
    # &lt;?xml version="1.0" encoding="UTF-8"?&gt;
    # &lt;root xmlns="http://example.org/"&gt;!&lt;x&gt;42&lt;/x&gt;&lt;/root&gt;
    my $simple = simpleXML( $xml, root =&gt; 'record' );
    # { record =&gt; { xmlns =&gt; 'http://example.org/', x =&gt; 42 } }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Struct implements a mapping between XML and Perl data structures. By default, the mapping preserves element order, so it also suits for &quot;document-oriented&quot; XML. In short, an XML element is represented as array reference with three parts:</p>

<pre>   [ $name =&gt; \%attributes, \@children ]
</pre>
<p>This data structure corresponds to the abstract data model of MicroXML &lt;http://www.w3.org/community/microxml/&gt;, a simplified subset of XML.</p>
<p>If your XML documents don't contain relevant attributes, you can also choose to map to this format:</p>

<pre>   [ $name =&gt; \@children ]   # element without attributes
   [ $name ]                 # empty tag without attributes
</pre>
<p>Both parsing (with XML::Struct::Reader or function &quot;readXML&quot;) and serializing (with XML::Struct::Writer or function &quot;writeXML&quot;) are fully based on XML::LibXML, so performance is better than XML::Simple and similar to XML::LibXML::Simple.</p> <h2>MODULES</h2>
<dl> 
<dt>XML::Struct::Reader</dt> 
<dd>Parse XML as stream into XML data structures.</dd> 
<dt>XML::Struct::Writer</dt> 
<dd>Write XML data structures to XML streams for serializing, SAX processing, or creating a DOM object.</dd> 
<dt>XML::Struct::Writer::Stream</dt> 
<dd>Simplified SAX handler for XML serialization.</dd> 
<dt>XML::Struct::Simple</dt> 
<dd>Transform XML data structure into simple form.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>The following functions are exported on request:</p> <h3>readXML( $source [, %options ] )</h3>
<p>Read an XML document with XML::Struct::Reader. The type of source (string, filename, URL, IO Handle...) is detected automatically. See XML::Struct::Reader for options. Options not known to XML::Struct::Reader are passed to XML::LibXML::Reader.</p> <h3>writeXML( $xml [, %options ] )</h3>
<p>Write an XML document/element with XML::Struct::Writer. See XML::Struct::Writer for options.</p> <h3>simpleXML( $element [, %options ] )</h3>
<p>Transform an XML document/element into simple key-value format as known from XML::Simple. See XML::Struct::Simple for options.</p> <h3>removeXMLAttr( $element )</h3>
<p>Transform XML structure with attributes to XML structure without attributes. The function does not modify the passed element but creates a modified copy.</p>
<p><i>this function is deprecated and will be removed in a future release!</i></p> <h2>EXAMPLE</h2>
<p>To give an example, with XML::Struct::Reader, this XML document:</p>

<pre>    &lt;root&gt;
      &lt;foo&gt;text&lt;/foo&gt;
      &lt;bar key=&quot;value&quot;&gt;
        text
        &lt;doz/&gt;
      &lt;/bar&gt;
    &lt;/root&gt;
</pre>
<p>is transformed to this structure:</p>

<pre>    [
      &quot;root&quot;, { }, [
        [ &quot;foo&quot;, { }, &quot;text&quot; ],
        [ &quot;bar&quot;, { key =&gt; &quot;value&quot; }, [
          &quot;text&quot;, 
          [ &quot;doz&quot;, { }, [ ] ]
        ] 
      ]
    ]
</pre>
<p>This module also supports a simple key-value (aka &quot;data-oriented&quot;) format, as used by XML::Simple. With option &quot;simple&quot; (or function &quot;simpleXML&quot;) the document given above would be transformed to this structure:</p>

<pre>    {
        foo =&gt; &quot;text&quot;,
        bar =&gt; {
            key =&gt; &quot;value&quot;,
            doz =&gt; {}
        }
    }
</pre> <h2>SEE ALSO</h2>
<p>This module was first created to be used in Catmandu::XML and turned out to also become a replacement for XML::Simple. See the former for more XML processing.</p>
<p>XML::Twig is another popular and powerfull module for stream-based processing of XML documents.</p>
<p>See XML::Smart, XML::Hash::LX, XML::Parser::Style::ETree, XML::Fast, and XML::Structured for different representations of XML data as data structures (feel free to implement converters from/to XML::Struct). XML::GenericJSON seems to be an outdated and incomplete attempt to capture more parts of XML Infoset in another data structure.</p>
<p>See JSONx for a kind of reverse direction (JSON in XML).</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
