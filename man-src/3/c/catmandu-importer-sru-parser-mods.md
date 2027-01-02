---
title: "Catmandu::Importer::SRU::Parser::mods(3)"
name: "catmandu-importer-sru-parser-mods"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser-mods/"
description: "Catmandu::Importer::SRU::Parser::mods – Package imports SRU responses with MODS records"
---

<p>Catmandu::Importer::SRU::Parser::mods – Package imports SRU responses with MODS records</p> <h2>SYNOPSIS</h2>
<pre><code>  my $importer = Catmandu::Importer::SRU-&gt;new(
    base =&gt; 'http://www.unicat.be/sru',
    query =&gt; '(isbn=0855275103 or isbn=3110035170 or isbn=9010017362 or isbn=9014026188)',
    recordSchema =&gt; 'mods',
    parser =&gt; 'mods',
  );</code></pre><h2>DESCRIPTION</h2>
<p>Uses Catmandu::Importer::MODS to transform MODS records of the SRU response into hashes.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski, &quot;&lt;jorol at cpan.org&gt;&quot;</p>
