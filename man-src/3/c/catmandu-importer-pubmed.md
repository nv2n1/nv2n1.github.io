---
title: "Catmandu::Importer::PubMed(3)"
name: "catmandu-importer-pubmed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-pubmed/"
description: "Catmandu::Importer::PubMed"
---

<pre>  Catmandu::Importer::PubMed - Package that imports PubMed data.
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Importer::PubMed;
  my %attrs = (
    term =&gt; 'github'
  );
  my $importer = Catmandu::Importer::PubMed-&gt;new(%attrs);
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    # ...
  });</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
