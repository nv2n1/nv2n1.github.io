---
title: "Catmandu::XSD(3)"
name: "catmandu-xsd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-xsd/"
description: "Catmandu::XSD – Modules for handling XML data with XSD compilation"
---

<p>Catmandu::XSD – Modules for handling XML data with XSD compilation</p> <h2>SYNOPSIS</h2>
<pre><code>    ## Converting XML to YAML/JSON/CSV/etc
    # Compile an XSD schema file and parse one shiporder.xml file
    catmandu convert XSD --root '{}shiporder'
                         --schemas demo/order/*.xsd
                         to YAML &lt; shiporder.xml
    # Same as above but parse more than one file into an array of records
    catmandu convert XSD --root '{}shiporder'
                         --schemas demo/order/*.xsd
                         --files 'data/*.xml'
                         to YAML
    # Same as above but all array of records are in a XML container file
    catmandu convert XSD --root '{}shiporder'
                         --schemas demo/order/*.xsd
                         --xpath '/Container/List//Record/Payload/*'
                         to YAML &lt; data/container.xml
    ## Convert an YAML/JSON/CSV into XML validated against an XSD schemas
    # Convert one shiporder YAML to XML
    catmandu convert YAML to XSD --root '{}shiporder'
                                 --schemas demo/order/*.xsd &lt; shiporder.YAML
    # Same as above but store multiple shiporders in the YAML into a separate file
    catmandu convert YAML to XSD --root '{}shiporder'
                                 --schemas demo/order/*.xsd
                                 --split 1
                                 &lt; shiporder.YAML
    # Same as above but use template toolkit to pack the XML into an container
    # (The xml record is stored in the 'xml' key which can be retrieved in the
    # template by [% xml %])
    catmandu convert YAML to XSD --root '{}shiporder'
                                 --schemas demo/order/*.xsd
                                 --template_before t/xml_header.tt
                                 --template t/xml_record.tt
                                 --template t/xml_footer.tt
                                 &lt; shiporder.YAML
     ## Example documents
     # Show an example how a valid XML document needs to be structured for an
     # XSD scheme.
     catmandu convert XSD --root {}shiporder
                          --schemas "t/demo/order/*xsd"
                          --example 1 to YAML</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::XSD contains modules for handling XML data within the Catmandu framework. Parsing and serializing is based on XML::Compile.</p>
<p>There are two modules available for handling XML data in the Catmandu framework: Catmandu::XML and Catmandu::XSD. The former one can be used when no XML schema is available for the data. It provides a simple interface to read in XML data and transform it to other formats. Because Catmandu::XML doesn't depend on an XSD schema, it can't know which fields in the input XML files are sequences or single value elements. Each record is parsed on its own. A record with content:</p>

<pre>    &lt;foo&gt;
      &lt;bar&gt;test&lt;/bar&gt;
    &lt;/foo&gt;
</pre>
<p>will be parsed into a YAML output like:</p>

<pre>    catmandu XML to YAML &lt; test.xml
    --
    bar: test
</pre>
<p>A record with content:</p>

<pre>    &lt;foo&gt;
      &lt;bar&gt;test&lt;/bar&gt;
      &lt;bar&gt;test&lt;/bar&gt;
    &lt;/foo&gt;
</pre>
<p>will be parsed into a YAL output like:</p>

<pre>    catmandu XML to YAML &lt; test2.xml
    --
    bar:
      - test
      - test
</pre>
<p>In the first case 'bar' will contain a string, in the second case an array. This might no be what you want in some programming projects. E.g. when you need the 'bar' field to be always an array of values, then you an XSD schema file is required containing the exact structure of the XML document:</p>

<pre>    test.xsd:
    &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot; ?&gt;
    &lt;xs:schema xmlns:xs=&quot;http://www.w3.org/2001/XMLSchema&quot;&gt;
        &lt;xs:element name=&quot;foo&quot;&gt;
         &lt;xs:complexType&gt;
          &lt;xs:sequence&gt;
            &lt;xs:element name=&quot;bar&quot; type=&quot;xs:string&quot; maxOccurs=&quot;unbounded&quot;/&gt;
          &lt;/xs:sequence&gt;
         &lt;/xs:complexType&gt;
        &lt;/xs:element&gt;
    &lt;/xs:schema&gt;
</pre>
<p>And now the test.xml and test2.xml can be parsed with help of Catmandu::XSD:</p>

<pre>    catmandu XSD --root '{}foo' --schemas test.xsd to YAML &lt; test.xml
    --
    bar:
      - test
    catmandu XSD --root '{}foo' --schemas test.xsd to YAML &lt; test2.xml
    --
    bar:
      - test
      - test
</pre> <h2>WILDCARDS</h2>
<p>Some XSD Schema allow for &quot;any&quot; or &quot;anyAttribute&quot; specifications in the schema. The Catmandu::XSD modules can't guess in these cases what the schema implementation is. These nodes will be parsed as XML::LibXML::Nodes in the resulting documents. Catmandu output formats such as Catmandu::Exporter::JSON can't handle these XML::LibXML::Node nodes. You have to implement yourself a Catmandu::Fix to translate these values in to plain string, array or hash elements.</p>
<p>But in general a round trip should be problematic:</p>

<pre>    catmandu XSD --root ... --schema wildcard.xsd to XSD  --root ... --schema wildcard.xsd &lt; data.xml
</pre> <h2>MIXED ELEMENTS</h2>
<p>ComplexType and ComplexContent in the XSD schema can be declared with the &quot;&lt;mixed=&quot;true&quot;&quot;&gt; attribute. This means that in the XML documents simple text and XML elements can be mixed as in:</p>

<pre>      Hello, I'm &lt;name&gt;John&lt;/name&gt; how can I &lt;bold&gt;help&lt;/bold&gt; you?
</pre>
<p>In these cases it is not know if the elements are required as an hash or should be ignored. By defaults Catmandu::XSD will parse these elements as XML::LibXML::Nodes documents. This behavious can be changed by setting the 'mixed' flag:</p>

<pre>    # All mixed elements will be XML::LibXML::Node-s
    catmandu XSD --root ... --schema mixed.xsd  &lt; data.xml
    # The mixed elements will be ignored, only the text will survive
    #
    #  Hello, I'm &lt;name&gt;John&lt;/name&gt; how can I &lt;bold&gt;help&lt;/bold&gt; you?
    #
    #  =&gt;  Hello, I'm John how can I help you?
    catmandu XSD --root ... --schema mixed.xsd --mixed TEXTUAL &lt; data.xml
    # The mixed text will be ignored, only the elements will survive
    #
    #  Hello, I'm &lt;name&gt;John&lt;/name&gt; how can I &lt;bold&gt;help&lt;/bold&gt; you?
    #
    #  =&gt;  { name =&gt; 'John' , bold =&gt; 'help' }
    catmandu XSD --root ... --schema mixed.xsd --mixed STRUCTURAL &lt; data.xml
    # The mixed elements will be a plain XML fragment string
    #
    #  Hello, I'm &lt;name&gt;John&lt;/name&gt; how can I &lt;bold&gt;help&lt;/bold&gt; you?
    #
    #  =&gt;  $r = 'Hello, I'm &lt;name&gt;John&lt;/name&gt; how can I &lt;bold&gt;help&lt;/bold&gt; you?'
    catmandu XSD --root ... --schema mixed.xsd --mixed XML_STRING &lt; data.xml
</pre> <h2>MODULES</h2>
<dl> 
<dt>Catmandu::Importer::XSD</dt> 
<dd>Parse and validate XML data using an XSD file for structural data.</dd> 
<dt>Catmandu::Exporter::XSD</dt> 
<dd>Serialize and validate XML data using an XSD file for structural data.</dd> 
<dt>Catmandu::Fix::xpath_map</dt> 
<dd>Map XML from XSD-any elements into data fields using XPath expressions.</dd>
</dl> <h2>BUGS, QUESTIONS, HELP</h2>
<p>Use the github issue tracker for any bug reports or questions on this module: https://github.com/LibreCat/Catmandu-XSD/issues</p> <h2>DISCLAIMER</h2>
<p>This module is based on XML::Compile and the Catmandu framework.</p>
<p>XML::Compile is the workhorse that forms the core of this module to compile XSD file into parser and serializers.</p>
<p>Catmandu is used to transform parsed XML into any format you like. Catmandu contains a simple DSL languages called Catmandu::Fix to create small scripts to manipulate data. The Catmandu toolkit is used by many university libraries to process metadata collections.</p>
<p>For more information on Catmandu visit: http://librecat.org/Catmandu/ or follow the blog posts at: https://librecatproject.wordpress.com/</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach , &quot;patrick.hochstenbach at ugent.be&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p> <h2>SEE ALSO</h2>
<p>XML::Compile , Catmandu , Template , Catmandu::XML</p>
