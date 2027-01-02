---
title: "Catmandu::Importer::MARC::ALEPHSEQ(3)"
name: "catmandu-importer-marc-alephseq"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc-alephseq/"
description: "Catmandu::Importer::MARC::ALEPHSEQ – Package that imports Ex Libris' Aleph sequential MARC records"
---

<p>Catmandu::Importer::MARC::ALEPHSEQ – Package that imports Ex Libris' Aleph sequential MARC records</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC --type ALEPHSEQ --fix "marc_map('245a','title')" &lt; /foo/usm01.txt
    # From perl
    use Catmandu;
    # import records from file
    my $importer = Catmandu-&gt;importer('MARC',file =&gt; '/foo/usm01.txt' , type =&gt; 'ALEPHSEQ');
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
