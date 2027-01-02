---
title: "Catmandu::Importer::Inspire(3)"
name: "catmandu-importer-inspire"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-inspire/"
description: "Catmandu::Importer::Inspire"
---

<pre>  Catmandu::Importer::Inspire - Package that imports Inspire data http://inspirehep.net/.
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Importer::Inspire;
  my %attrs = (
    id =&gt; '1203476',
    fmt =&gt; 'endnote',
  );
  my $importer = Catmandu::Importer::Inspire-&gt;new(%attrs);
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    # ...
  });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>id</dt> 
<dd>Retrieve record by its Inspire ID.</dd> 
<dt>doi</dt> 
<dd>Retrieve record by its DOI from Inspire database.</dd> 
<dt>query</dt> 
<dd>Get results by an arbitrary query.</dd> 
<dt>fmt</dt> 
<dd>Specify the format to be delivered. Default is to 'endnote'. Other formats are 'nlm', 'marc' and 'dc'.</dd> 
<dt>limit</dt> 
<dd>Maximum number of records. Default is to 25.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable, Catmandu::ArXiv, Catmandu::CrossRef</p>
