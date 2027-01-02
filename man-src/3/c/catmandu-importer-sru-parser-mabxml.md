---
title: "Catmandu::Importer::SRU::Parser::mabxml(3)"
name: "catmandu-importer-sru-parser-mabxml"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-sru-parser-mabxml/"
description: "Catmandu::Importer::SRU::Parser::mabxml – Package transforms SRU responses into Catmandu MAB2"
---

<p>Catmandu::Importer::SRU::Parser::mabxml – Package transforms SRU responses into Catmandu MAB2</p> <h2>SYNOPSIS</h2>
<pre><code>    my %attrs = (
        base =&gt; 'http://sru.gbv.de/gvk',
        query =&gt; '1940-5758',
        recordSchema =&gt; 'mabxml' ,
        parser =&gt; 'mabxml' ,
    );
    my $importer = Catmandu::Importer::SRU-&gt;new(%attrs);</code></pre><h2>DESCRIPTION</h2>
<p>Each mabxml response will be transformed into the format defined by Catmandu::Importer::PICA</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
