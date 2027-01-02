---
title: "Catmandu::Importer::MARC::MiJ(3)"
name: "catmandu-importer-marc-mij"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-marc-mij/"
description: "Catmandu::Importer::MARC::MiJ – Package that imports MARC-in-JSON records"
---

<p>Catmandu::Importer::MARC::MiJ – Package that imports MARC-in-JSON records</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert MARC --type MiJ --fix "marc_map('245a','title')" &lt; /foo/bar.json
    # From perl
    use Catmandu;
    # import records from file
    my $importer = Catmandu-&gt;importer('MARC',file =&gt; '/foo/bar.json', type =&gt; 'MiJ');
    my $fixer    = Catmandu-&gt;fixer("marc_map('245a','title')");
    $importer-&gt;each(sub {
        my $item = shift;
        ...
    });
    # or using the fixer
    $fixer-&gt;fix($importer)-&gt;each(sub {
        my $item = shift;
        printf "title: %s\n" , $item-&gt;{title};
    });</code></pre><h2>METHODS</h2> <h3>new(file =&gt; $file , fh =&gt; $fh , id =&gt; $field)</h3>
<p>Parse a file or a filehandle into a Catmandu::Iterable. Optionally provide an id attribute specifying the source of the system identifer '_id' field (e.g. '001').</p> <h2>INHERTED METHODS</h2> <h3>count</h3> <h3>each(&amp;callback)</h3> <h3>...</h3>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited.</p> <h2>SEE ALSO</h2>
<p>MARC::File::MARCMaker</p>
