---
title: "Catmandu::Importer::Blacklight(3)"
name: "catmandu-importer-blacklight"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-blacklight/"
description: "Catmandu::Importer::Blacklight – Import records from a Blacklight catalog"
---

<p>Catmandu::Importer::Blacklight – Import records from a Blacklight catalog</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    $ catmandu convert Blacklight --url http://lib.ugent.be/catalog -q Schopenhauer
    # In perl
    use Catmandu::Importer::Blacklight;
    my $importer = Catmandu::Importer::Blacklight-&gt;new(
                    url =&gt; "...",
                    q   =&gt; "..."
      );
    my $n = $importer-&gt;each(sub {
        my $hashref = $_[0];
        # ...
    });</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>url</dt> 
<dd>Blacklight catalog Base URL. Required</dd> 
<dt>q</dt> 
<dd>Query string to search. Required</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The Catmandu::Importer::Blacklight methods are not idempotent: Blacklight feeds can only be read once.</p> <h2>SEE ALSO</h2>
<p>&lt;http://projectblacklight.org/&gt; , Catmandu::Importer , Catmandu::Iterable</p>
