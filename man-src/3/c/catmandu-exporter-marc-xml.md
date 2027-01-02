---
title: "Catmandu::Exporter::MARC::XML(3)"
name: "catmandu-exporter-marc-xml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-marc-xml/"
description: "Catmandu::Exporter::MARC::XML – Exporter for MARC records to MARCXML"
---

<p>Catmandu::Exporter::MARC::XML – Exporter for MARC records to MARCXML</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC to MARC --type XML &lt; /foo/data.mrc
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('MARC', file =&gt; "/foo/bar.mrc" , type =&gt; 'ISO');
    my $exporter = Catmandu-&gt;exporter('MARC', file =&gt; "marc.xml", type =&gt; 'XML' );
    $exporter-&gt;add($importer);
    $exporter-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Exporter::MARC serializes MARC records as XML.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>record</dt> 
<dd>the key containing the marc record (default: 'record')</dd> 
<dt>record_format</dt> 
<dd>Optionally set to 'MARC-in-JSON' when the input format is in MARC-in-JSON</dd> 
<dt>collection</dt> 
<dd>add a marc:collection header when true (default: true)</dd> 
<dt>xml_declaration</dt> 
<dd>add a xml declaration when true (default: true)</dd> 
<dt>skip_empty_subfields</dt> 
<dd>skip fields which don't contain any data (default: false)</dd> 
<dt>pretty</dt> 
<dd>pretty-print XML</dd>
</dl> <h2>METHODS</h2>
<p>See Catmandu::Exporter, Catmandu::Addable, Catmandu::Fixable, Catmandu::Counter, and Catmandu::Logger for a full list of methods.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::MARC::XML</p>
