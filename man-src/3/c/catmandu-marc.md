---
title: "Catmandu::MARC(3)"
name: "catmandu-marc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-marc/"
description: "Catmandu::MARC – Catmandu modules for working with MARC data"
---

<p>Catmandu::MARC – Catmandu modules for working with MARC data</p> <h2>SYNOPSIS</h2>
<pre><code> # On the command line
 $ catmandu convert MARC to JSON &lt; data.mrc
 $ catmandu convert MARC --type MiJ to YAML &lt; data.marc_in_json
 $ catmandu convert MARC --fix "marc_map(245,title)" &lt; data.mrc
 $ catmandu convert MARC --fix myfixes.txt &lt; data.mrc
 myfixes:
 marc_map("245a", title)
 marc_map("5**", note.$append)
 marc_map('710','my.authors.$append')
 marc_map('008_/35-35','my.language')
 remove_field(record)
 add_field(my.funny.field,'test123')
 $ catmandu import MARC --fix myfixes.txt to ElasticSearch --index_name 'catmandu' &lt; data.marc
 # In perl
 use Catmandu;
 my $importer = Catmandu-&gt;importer('MARC', file =&gt; 'data.mrc' );
 my $fixer    = Catmandu-&gt;fixer('myfixes.txt');
 my $store    = Catmandu-&gt;store('ElasticSearch', index_name =&gt; 'catmandu');
 $store-&gt;add_many(
    $fixer-&gt;fix($importer)
 );</code></pre><h2>MODULES</h2>
<ul> <li>Catmandu::MARC::Tutorial</li> <li>Catmandu::Importer::MARC</li> <li>Catmandu::Importer::MARC::ALEPHSEQ</li> <li>Catmandu::Importer::MARC::ISO</li> <li>Catmandu::Importer::MARC::Line</li> <li>Catmandu::Importer::MARC::Lint</li> <li>Catmandu::Importer::MARC::MARCMaker</li> <li>Catmandu::Importer::MARC::MicroLIF</li> <li>Catmandu::Importer::MARC::MiJ</li> <li>Catmandu::Importer::MARC::RAW</li> <li>Catmandu::Importer::MARC::Record</li> <li>Catmandu::Importer::MARC::XML</li> <li>Catmandu::Exporter::MARC</li> <li>Catmandu::Exporter::MARC::ALEPHSEQ</li> <li>Catmandu::Exporter::MARC::ISO</li> <li>Catmandu::Exporter::MARC::Line</li> <li>Catmandu::Exporter::MARC::MARCMaker</li> <li>Catmandu::Exporter::MARC::MiJ</li> <li>Catmandu::Exporter::MARC::XML</li> <li>Catmandu::Fix::marc_add</li> <li>Catmandu::Fix::marc_append</li> <li>Catmandu::Fix::marc_copy</li> <li>Catmandu::Fix::marc_cut</li> <li>Catmandu::Fix::marc_decode_dollar_subfields</li> <li>Catmandu::Fix::marc_in_json</li> <li>Catmandu::Fix::marc_map</li> <li>Catmandu::Fix::marc_paste</li> <li>Catmandu::Fix::marc_remove</li> <li>Catmandu::Fix::marc_replace_all</li> <li>Catmandu::Fix::marc_set</li> <li>Catmandu::Fix::marc_sort</li> <li>Catmandu::Fix::marc_spec</li> <li>Catmandu::Fix::marc_xml</li> <li>Catmandu::Fix::Bind::marc_each</li> <li>Catmandu::Fix::Condition::marc_all_match</li> <li>Catmandu::Fix::Condition::marc_any_match</li> <li>Catmandu::Fix::Condition::marc_has</li> <li>Catmandu::Fix::Condition::marc_has_many</li> <li>Catmandu::Fix::Condition::marc_match</li> <li>Catmandu::Fix::Condition::marc_spec_has</li> <li>Catmandu::Fix::Inline::marc_map</li> <li>Catmandu::Fix::Inline::marc_add</li> <li>Catmandu::Fix::Inline::marc_remove</li> <li>Catmandu::Fix::Inline::marc_set</li>
</ul> <h2>DESCRIPTION</h2>
<p>With Catmandu, LibreCat tools abstract digital library and research services as data warehouse processes. As stores we reuse MongoDB or ElasticSearch providing us with developer friendly APIs. Catmandu works with international library standards such as MARC, MODS and Dublin Core, protocols such as OAI-PMH, SRU and open repositories such as DSpace and Fedora. And, of course, we speak the evolving Semantic Web.</p>
<p>Follow us on &lt;http://librecat.org&gt; and read an introduction into Catmandu data processing at &lt;https://github.com/LibreCat/Catmandu/wiki&gt;.</p> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Importer, Catmandu::Fix, Catmandu::Store, MARC::Spec</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</li> <li>Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</li> <li>Johann Rolschewski, &quot;jorol at cpan.org&quot;</li> <li>Chris Cormack</li> <li>Robin Sheat</li> <li>Carsten Klee, &quot;klee at cpan.org&quot;</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2012- Patrick Hochstenbach , Carsten Klee, Johann Rolschewski</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
