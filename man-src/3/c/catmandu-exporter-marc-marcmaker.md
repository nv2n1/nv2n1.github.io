---
title: "Catmandu::Exporter::MARC::MARCMaker(3)"
name: "catmandu-exporter-marc-marcmaker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-marc-marcmaker/"
description: "Catmandu::Exporter::MARC::MARCMaker – Exporter for MARC records to USMARC"
---

<p>Catmandu::Exporter::MARC::MARCMaker – Exporter for MARC records to USMARC</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC --type XML to MARC --type MARCMaker &lt; /foo/data.mrc
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('MARC', file =&gt; "/foo/bar.mrc" , type =&gt; 'XML');
    my $exporter = Catmandu-&gt;exporter('MARC', file =&gt; "marc.xml", type =&gt; 'MARCMaker' );
    $exporter-&gt;add($importer);
    $exporter-&gt;commit;</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Write output to a local file given by its path or file handle. Alternatively a scalar reference can be passed to write to a string and a code reference can be used to write to a callback function.</dd> 
<dt>fh</dt> 
<dd>Write the output to an IO::Handle. If not specified, Catmandu::Util::io is used to create the output handle from the &quot;file&quot; argument or by using STDOUT.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to exported items.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the output stream &quot;fh&quot;. Set to &quot;&quot;:utf8&quot;&quot; by default.</dd>
</dl> <h2>METHODS</h2>
<p>See Catmandu::Exporter, Catmandu::Addable, Catmandu::Fixable, Catmandu::Counter, and Catmandu::Logger for a full list of methods.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter</p>
