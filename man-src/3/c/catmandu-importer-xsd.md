---
title: "Catmandu::Importer::XSD(3)"
name: "catmandu-importer-xsd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-xsd/"
description: "Catmandu::Importer::XSD – Import and validate serialized XML documents"
---

<p>Catmandu::Importer::XSD – Import and validate serialized XML documents</p> <h2>SYNOPSIS</h2>
<pre><code>    # Compile an XSD schema file and parse one shiporder.xml file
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
    # In Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('XSD',
                file =&gt; 'ex/data.xml'
                root =&gt; ...,
                schemas =&gt; [ ...]
    );
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>This is a Catmandu::Importer for parsing and validating XML data using one or more XSD schema files.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>files</dt> 
<dd>Optional. Don't read the content from the standard input but use the 'files' parameter as a glob for one or more filenames. E.g.  <pre>    catmandu ... --files 'data/input/*.xml'
    </pre> </dd> 
<dt>examples</dt> 
<dd>Optional. Don't do anything only show an example output how a document should be structured in the given XSD scheme. E.g.  <pre>    catmandu convert XSD --root {}shiporder --schemas &quot;t/demo/ead/*xsd&quot; --example 1 to YAML
    </pre> </dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>root</dt> 
<dd>Required. The name (and namespace) of the root element of the XML document. E.g.:  <pre>    {}shiporder
    {http://www.loc.gov/mods/v3}mods
    {urn:isbn:1-931666-22-9}ead
    </pre> </dd> 
<dt>schemas</dt> 
<dd>Required. An array or comma separated list of XSD schema locations.</dd> 
<dt>xpath</dt> 
<dd>Optional. An XPath expression, the XML container in which the PNX record can be found. Default : /oai:OAI-PMH/oai:ListRecords//oai:record/oai:metadata/*</dd> 
<dt>prefixes</dt> 
<dd>Optional. An array or comma delimited string of namespace prefixes to be used hand handling XML files. E.g.  <pre>    # On the command line:
    catmandu ... --prefixes ead:urn:isbn:1-931666-22-9,...
    # In Perl
    prefixes =&gt; [
        ead =&gt; 'urn:isbn:1-931666-22-9' ,
        ... =&gt; ...
    ]
    </pre> </dd> 
<dt>mixed</dt> 
<dd>Optional. The handling of mixed element content. One of ATTRIBUTES (default), TEXTUAL, STRUCTURAL, XML_NODE, XML_STRING, CODE reference. See also Catmandu::XSD and XML::Compile::Translate::Reader</dd> 
<dt>any_element</dt> 
<dd>Optional. The handling of &quot;&lt;any&quot;&gt; content in schemas. One of TAKE_ALL (default: process as XML::LibXML::Node) , SKIP_ALL (ignore these) , XML_STRING (process as string) , CODE (provide a reference to parse the data). See XML::Compile::Translate::Reader</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, Catmandu::XSD</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach , &quot;patrick.hochstenbach at ugent.be&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
