---
title: "Catmandu::Importer::Mock(3)"
name: "catmandu-importer-mock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-mock/"
description: "Catmandu::Importer::Mock – Mock importer used for testing purposes"
---

<p>Catmandu::Importer::Mock – Mock importer used for testing purposes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu;
    my $importer = Catmandu-&gt;importer('Mock');
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd> 
<dt>size</dt> 
<dd>Number of items. If not set, an endless stream is imported.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::Null</p>
