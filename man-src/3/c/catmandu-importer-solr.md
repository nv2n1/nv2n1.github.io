---
title: "Catmandu::Importer::Solr(3)"
name: "catmandu-importer-solr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-solr/"
description: "Catmandu::Importer::Solr – Catmandu module to import data from a Solr endpoint"
---

<p>Catmandu::Importer::Solr – Catmandu module to import data from a Solr endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert Solr --url "http://localhost:8983/solr" --query "type:book"
    # From perl
    use Catmandu;
    my %attrs = (
        url =&gt; "http://localhost:8983/solr",
        query =&gt; 'type:book',
        bag_field =&gt; '_bag',
        id_field =&gt; '_id'
    );
    my $importer = Catmandu-&gt;importer('Solr',%attrs);
    $importer-&gt;each(sub {
            my $row_hash = shift;
            ...
    });</code></pre><h2>AUTHOR</h2>
<p>Nicolas Franck, &quot;nicolas.franck at ugent.be&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Importer , Catmandu::Store::Solr</p>
