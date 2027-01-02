---
title: "Catmandu::Blacklight(3)"
name: "catmandu-blacklight"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-blacklight/"
description: "Catmandu::Blacklight – Catmandu modules for working with Blacklight catalogs"
---

<p>Catmandu::Blacklight – Catmandu modules for working with Blacklight catalogs</p> <h2>SYNOPSIS</h2>
<pre><code>  # From the command line
  $ catmandu convert Blacklight --url http://lib.ugent.be/catalog -q Schopenhauer
  
  # From Perl
  use Catmandu;
  my $importer = Catmandu-&gt;importer('Blacklight',
                      url =&gt; 'http://lib.ugent.be/catalog' , 
                      q   =&gt; 'Schopenhauer');
  $importer-&gt;each(sub {
           my $item = shift;
           print "%s %s\n", $item-&gt;{_id} , $item-&gt;{title}-&gt;[0];
  });</code></pre><h2>MODULES</h2>
<dl> 
<dt>•</dt> 
<dd>Catmandu::Importer::Blacklight</dd>
</dl> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Patrick Hochstenbach</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
