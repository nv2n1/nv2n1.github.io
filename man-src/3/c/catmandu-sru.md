---
title: "Catmandu::SRU(3)"
name: "catmandu-sru"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-sru/"
description: "Catmandu::SRU – Catmandu module for working with SRU data"
---

<p>Catmandu::SRU – Catmandu module for working with SRU data</p> <h2>SYNOPSIS</h2>
<pre><code> # On the command line
 $ catmandu convert SRU --base http://www.unicat.be/sru --query data
 $ catmandu convert SRU --base http://www.unicat.be/sru --query data --recordSchema marcxml
 $ catmandu convert SRU --base http://www.unicat.be/sru --query data --recordSchema marcxml --parser marcxml
 # create a config file: catmandu.yml
 $ cat catmandu.yml
 ---
 importer:
   unicat:
     package: SRU
     options:
        base: http://www.unicat.be/sru
        recordSchema: marcxml
        parser: marcxml
  $ catmandu convert unicat --query data
  # If you have Catmandu::MARC installed
  $ catmandu convert unicat --query data --fix 'marc_map("245a","title"); retain_field("title")' to CSV
  # The example above in perl
  use Catmandu -load;
  my $importer = Catmandu-&gt;importer('unicat', query =&gt; 'data');
  my $fixer    = Catmandu-&gt;fixer(['marc_map("245a","title")','retain_field("title")']);
  my $export   = Catmandu-&gt;exporter('CSV');
  $exporter-&gt;add_many($fixer-&gt;fix($importer));
  $exporter-&gt;commit;</code></pre><h2>MODULES</h2>
<dl> 
<dt>Catmandu::Importer::SRU</dt> 
 
<dt>Catmandu::Importer::SRU::Parser</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::raw</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::simple</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::struct</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::marcxml</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::meta</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::mods</dt> 
 
<dt>Catmandu::Importer::SRU::Parser::picaxml</dt> 
 
<dt>Catmandu::Fix::search_sru</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Importer, Catmandu::Fix, Catmandu::Exporter, Catmandu::MARC</p> <h2>AUTHOR</h2>
<p>Wouter Willaert, &quot;&lt;wouterw@inuits.eu&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p>
<p>Jakob Voss &quot;&lt;jakob.voss at gbv.de&gt;&quot;</p>
<p>Johann Rolschewski &quot;&lt;jorol at cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
