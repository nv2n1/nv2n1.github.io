---
title: "Catmandu::Importer::SRU::Parser(3)"
name: "catmandu-importer-sru-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser/"
description: "Catmandu::Importer::SRU::Parser – Package transforms SRU responses into Perl"
---

<p>Catmandu::Importer::SRU::Parser – Package transforms SRU responses into Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyParser;
  use Moo;
  sub parse {
        my ($self,$record) = @_;
        my $schema  = $record-&gt;{recordSchema};
        my $packing = $record-&gt;{recordPacking};
        my $data    = $record-&gt;{recordData};
        ... do some magic...
        return $perl_hash;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Catmandu::Importer::SRU can optionally include a parser to transform the returned records from SRU requests. Any such parser needs to implement one instance method &quot;parse&quot; which receives an SRU-record and returns a perl hash.</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
