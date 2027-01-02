---
title: "Catmandu::RIS(3)"
name: "catmandu-ris"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-ris/"
description: "Catmandu::RIS – Catmandu modules for working with RIS data"
---

<p>Catmandu::RIS – Catmandu modules for working with RIS data</p> <h2>SYNOPSIS</h2>
<pre><code>  catmandu convert RIS &lt; input.txt
  # Use the --human option to translate RIS tags into human readable strings
  catmandu convert RIS --human 1 &lt; input.txt
  # Provide a comma separated mapping file to translate RIS tags
  catmandu convert RIS --human mappings/my_tags.txt &lt; input.txt</code></pre><h2>MODULES</h2>
<ul> <li>Catmandu::Exporter::RIS</li> <li>Catmandu::Importer::RIS</li>
</ul> <h2>MAPPING</h2>
<p>See the examples in the package &lt;https://github.com/LibreCat/Catmandu-RIS/tree/master/examples&gt; for some hints how to create a mapping.</p> <h2>Author</h2>
<p>Nicolas Steenlant</p> <h2>CONTRIBUTORS</h2>
<p>Vitali Peil</p>
<p>Patrick Hochstenbach</p>
<p>Nicolas Franck</p>
<p>Mohammad S Anwar</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Exporter, Catmandu::Importer</p> <h3>for other bibliographic formats</h3>
<p>Catmandu::BibTeX</p>
