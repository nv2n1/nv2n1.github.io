---
title: "Catmandu::Importer::MARC::Line(3)"
name: "catmandu-importer-marc-line"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc-line/"
description: "Catmandu::Importer::MARC::Line – Package that imports Index Data's MARC Line records"
---

<p>Catmandu::Importer::MARC::Line – Package that imports Index Data's MARC Line records</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC --type Line --fix 'marc_map("245a","title")' &lt; t/code4lib.line
    $ catmandu convert MARC --type Line to MARC --type XML &lt; t/code4lib.line
    # From perl
    use Catmandu;
    # import records from file
    my $importer = Catmandu-&gt;importer('MARC',file =&gt; 't/code4lib.line' , type =&gt; 'Line');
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
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski, &lt;jorol at cpan&gt;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Importer, Catmandu::Iterable</p>
