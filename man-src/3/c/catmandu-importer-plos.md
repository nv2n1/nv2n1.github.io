---
title: "Catmandu::Importer::PLoS(3)"
name: "catmandu-importer-plos"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-plos/"
description: "Catmandu::Importer::PLoS"
---

<pre>  Catmandu::Importer::PLoS - Package that imports PLoS data.
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Importer::PLoS;
  my %attrs = (
    query =&gt; 'github',
    api_key =&gt; ''
  );
  my $importer = Catmandu::Importer::PLoS-&gt;new(%attrs);
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    # ...
  });</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
