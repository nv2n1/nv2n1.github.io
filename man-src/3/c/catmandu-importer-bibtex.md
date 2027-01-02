---
title: "Catmandu::Importer::BibTeX(3)"
name: "catmandu-importer-bibtex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-bibtex/"
description: "Catmandu::Importer::BibTeX – a BibTeX importer"
---

<p>Catmandu::Importer::BibTeX – a BibTeX importer</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Importer::BibTeX;
    my $importer = Catmandu::Importer::BibTeX-&gt;new(file =&gt; "/foo/bar.bib");
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>DESCRIPTION</h2>
<p>Citekey and reference type are imported as field &quot;_citekey&quot; and &quot;_type&quot;, respectively.</p> <h2>METHODS</h2>
<p>All methods of Catmandu::Importer and by this Catmandu::Iterable are inherited.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter::BibTeX, BibTeX::Parser</p>
