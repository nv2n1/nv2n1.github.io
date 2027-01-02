---
title: "Catmandu::Exporter::XSD(3)"
name: "catmandu-exporter-xsd"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-xsd/"
description: "Catmandu::Exporter::XSD – Export and validate XML documents"
---

<p>Catmandu::Exporter::XSD – Export and validate XML documents</p> <h2>SYNOPSIS</h2>
<pre><code>    # Convert one shiporder YAML to XML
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
    use Catmandu;
    # Print to STDOUT
    my $exporter = Catmandu-&gt;exporter('XSD',
                        root =&gt; ...
                        schemas =&gt; ...
    );
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    $exporter-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Catmandu::Exporter for converting Perl into valided XML documents using an XSD schema file.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path. Alternatively a scalar reference can be passed to write to a string.</dd> 
<dt>fh</dt> 
<dd>Write output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output stream from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>split</dt> 
<dd>Optional. Don't write to the file (or STDOUT) and split the output documents into one or more files. E.g.  <pre>    catmandu ... to XSD --root ... --schemas ... --split 1  &lt; data
    </pre> </dd> 
<dt>split_pattern</dt> 
<dd>Optional. Use a FORMAT as template for naming output files. Uses the '_id' field in the data or an incremental counter as input. E.g.  <pre>    # Creates 000001.xml , 000002.xml, etc
    catmandu ... to XSD --root ... --schemas ... --split 1 --split_pattern '%-6.6d.xml' &lt; data
    </pre> </dd> 
<dt>split_directory</dt> 
<dd>Optional. Specify the directory in which the split files need to be written.</dd> 
<dt>template</dt> 
<dd>Optional. A template toolkit template to be used for creating each XML output record. Gets as input the input data plus the XML serialized form in the 'xml' field.</dd> 
<dt>template_before</dt> 
<dd>Optional. The template toolkit template to be used as XML header.</dd> 
<dt>template_after</dt> 
<dd>Optional. The template toolkit template to be used as XML footer.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>root</dt> 
<dd>Required. The name (and namespace) of the root element of the XML document. E.g.:  <pre>    {}shiporder
    {http://www.loc.gov/mods/v3}mods
    {urn:isbn:1-931666-22-9}ead
    </pre> </dd> 
<dt>schemas</dt> 
<dd>Required. An array or comma separated list of XSD schema locations.</dd> 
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
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter, Catmandu::XSD , Template</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach , &quot;patrick.hochstenbach at ugent.be&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
