---
title: "Catmandu::Importer::SRU::Parser::marcxml(3)"
name: "catmandu-importer-sru-parser-marcxml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser-marcxml/"
description: "Catmandu::Importer::SRU::Parser::marcxml – Package transforms SRU responses into Catmandu MARC"
---

<p>Catmandu::Importer::SRU::Parser::marcxml – Package transforms SRU responses into Catmandu MARC</p> <h2>SYNOPSIS</h2>
<pre><code>  my $importer = Catmandu::Importer::SRU-&gt;new(
    base =&gt; 'http://www.unicat.be/sru',
    query =&gt; '(isbn=0855275103 or isbn=3110035170 or isbn=9010017362 or isbn=9014026188)',
    recordSchema =&gt; 'marcxml',
    parser =&gt; 'marcxml',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Each MARCXML response will be transformed into an format as defined by Catmandu::Importer::MARC</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
