---
title: "XML::Struct::Reader(3)"
name: "xml-struct-reader"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-struct-reader/"
description: "XML::Struct::Reader – Read XML streams into XML data structures"
---

<p>XML::Struct::Reader – Read XML streams into XML data structures</p> <h2>SYNOPSIS</h2>
<pre><code>    my $reader = XML::Struct::Reader-&gt;new( from =&gt; "file.xml" );
    my $data   = $reader-&gt;read;</code></pre><h2>DESCRIPTION</h2>
<p>This module reads an XML stream (via XML::LibXML::Reader) into XML::Struct/MicroXML data structures.</p> <h2>METHODS</h2> <h3>read = readNext ( [ $stream ] [, $path ] )</h3>
<p>Read the next XML element from a stream. If no path option is specified, the reader's path option is used (&quot;&quot;*&quot;&quot; by default, first matching the root, then every other element).</p> <h3>readDocument( [ $stream ] [, $path ] )</h3>
<p>Read an entire XML document. In contrast to &quot;read&quot;/&quot;readNext&quot;, this method always reads the entire stream. The return value is the first element (that is the root element by default) in scalar context and a list of elements in array context. Multiple elements can be returned for instance when a path was specified to select document fragments.</p> <h3>readElement( [ $stream ] )</h3>
<p>Read an XML element from a stream and return it as array reference with element name, attributes, and child elements. In contrast to method &quot;read&quot;, this method expects the stream to be at an element node (&quot;$stream-&gt;nodeType == 1&quot;) or bad things might happed.</p> <h3>readAttributes( [ $stream ] )</h3>
<p>Read all XML attributes from a stream and return a (possibly empty) hash reference.</p> <h3>readContent( [ $stream ] )</h3>
<p>Read all child elements of an XML element and return the result as (possibly empty) array reference. Significant whitespace is only included if option &quot;whitespace&quot; is enabled.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>from</dt> 
<dd>A source to read from. Possible values include a string or string reference with XML data, a filename, an URL, a file handle, instances of XML::LibXML::Document or XML::LibXML::Element, and a hash reference with options passed to XML::LibXML::Reader.</dd> 
<dt>stream</dt> 
<dd>A XML::LibXML::Reader to read from. If no stream has been defined, one must pass a stream parameter to the &quot;read...&quot; methods. Setting a source with option &quot;from&quot; automatically sets a stream.</dd> 
<dt>attributes</dt> 
<dd>Include attributes (enabled by default). If disabled, the representation of an XML element will be  <pre>   [ $name =&gt; \@children ]
    </pre> <p>instead of</p>  <pre>   [ $name =&gt; \%attributes, \@children ]
    </pre> </dd> 
<dt>path</dt> 
<dd>Optional path expression to be used as default value when calling &quot;read&quot;. Pathes must either be absolute (starting with &quot;&quot;/&quot;&quot;) or consist of a single element name. The special name &quot;&quot;*&quot;&quot; matches all element names. <p>A path is a very reduced form of an XPath expressions (no axes, no &quot;&quot;..&quot;&quot;, no node tests, &quot;//&quot; only at the start...). Namespaces are not supported yet.</p> </dd> 
<dt>whitespace</dt> 
<dd>Include ignorable whitespace as text elements (disabled by default)</dd> 
<dt>ns</dt> 
<dd>Define how XML namespaces should be processed. By default (value '&quot;keep&quot;'), this document:  <pre>    &lt;doc&gt;
      &lt;x:foo xmlns:x=&quot;http://example.org/&quot; bar=&quot;doz&quot; /&gt;
    &lt;/doc&gt;
    </pre> <p>is transformed to this structure, keeping namespace prefixes and declarations as unprocessed element names and attributes:</p>  <pre>    [ 'doc', {}, [
        [
          'x:foo', {
              'bar' =&gt; 'doz',
              'xmlns:x' =&gt; 'http://example.org/'
          }
        ]
    ]
    </pre> <p>Setting this option to '&quot;strip&quot;' will remove all namespace prefixes and namespace declaration attributes, so the result would be:</p>  <pre>    [ 'doc', {}, [
        [
          'foo', {
              'bar' =&gt; 'doz'
          }
        ]
    ]
    </pre> <p>Setting this option to '&quot;disallow&quot;' results in an error when namespace prefixes or declarations are read.</p> <p>Expanding namespace URIs ('&quot;expand'&quot;) is not supported yet.</p> </dd> 
<dt>simple</dt> 
<dd>Convert XML to simple key-value structure (SimpleXML) with XML::Struct::Simple.</dd> 
<dt>depth</dt> 
<dd>Only transform to a given depth, starting at 0 for the root node. Negative values, non-numeric values or &quot;undef&quot; are ignored (unlimited depth as default). <p>XML elements below the depth are converted to SimpleXML by default or to MicroXML if option &quot;simple&quot; is enabled. This can be configured with option &quot;deep&quot;.</p> <p>This option is useful for instance to access document-oriented XML embedded in data oriented XML.</p> </dd> 
<dt>deep</dt> 
<dd>How to transform elements below given &quot;depth&quot;. This option is experimental.</dd> 
<dt>root</dt> 
<dd>Include root element when converting to SimpleXML. Disabled by default.</dd> 
<dt>content</dt> 
<dd>Name of text content when converting to SimpleXML.</dd>
</dl>
