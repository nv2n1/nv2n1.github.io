---
title: "Catmandu::Importer::MARC::ISO(3)"
name: "catmandu-importer-marc-iso"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc-iso/"
description: "Catmandu::Importer::MARC::ISO – Package that imports ISO MARC records"
---

<p>Catmandu::Importer::MARC::ISO – Package that imports ISO MARC records</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line (ISO is the default importer for MARC)
    $ catmandu convert MARC --fix "marc_map('245a','title')" &lt; /foo/bar.mrc
    # From perl
    use Catmandu;
    # import records from file
    my $importer = Catmandu-&gt;importer('MARC',file =&gt; '/foo/bar.mrc');
    my $fixer    = Catmandu-&gt;fixer("marc_map('245a','title')");
    $importer-&gt;each(sub {
        my $item = shift;
        ...
    });
    # or using the fixer
    $fixer-&gt;fix($importer)-&gt;each(sub {
        my $item = shift;
        printf "title: %s\n" , $item-&gt;{title};
    });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>id</dt> 
<dd>The MARC field which contains the system id (default: 001)</dd> 
<dt>file</dt> 
<dd>Read input from a local file given by its path. Alternatively a scalar reference can be passed to read from a string.</dd> 
<dt>fh</dt> 
<dd>Read input from an IO::Handle. If not specified, Catmandu::Util::io is used to create the input stream from the &quot;file&quot; argument or by using STDIN.</dd> 
<dt>encoding</dt> 
<dd>Binmode of the input stream &quot;fh&quot;. Set to &quot;:utf8&quot; by default.</dd> 
<dt>fix</dt> 
<dd>An ARRAY of one or more fixes or file scripts to be applied to imported items.</dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, Catmandu::Iterable</p>
