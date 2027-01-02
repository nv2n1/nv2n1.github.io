---
title: "Catmandu::OAI(3)"
name: "catmandu-oai"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-oai/"
description: "Catmandu::OAI – Catmandu modules for working with OAI repositories"
---

<p>Catmandu::OAI – Catmandu modules for working with OAI repositories</p> <h2>SYNOPSIS</h2>
<pre><code>  # From the command line
  $ catmandu convert OAI --url http://biblio.ugent.be/oai --set allFtxt
  $ catmandu convert OAI --url http://biblio.ugent.be/oai --metadataPrefix mods --set books
  $ catmandu convert OAI --url http://biblio.ugent.be/oai --metadataPrefix mods --set books --handler raw
  $ catmandu import OAI --url http://biblio.ugent.be/oai --set allFtxt to MongoDB --database-name biblio
  # Harvest repository description
  $ catmandu convert OAI --url http://myrepo.org/oai --identify 1
  # Harvest identifiers
  $ catmandu convert OAI --url http://myrepo.org/oai --listIdentifiers 1
  # Harvest sets
  $ catmandu convert OAI --url http://myrepo.org/oai --listSets 1
  # Harvest metadataFormats
  $ catmandu convert OAI --url http://myrepo.org/oai --listMetadataFormats 1
  # Harvest one record
  $ catmandu convert OAI --url http://myrepo.org/oai --getRecord 1 --identifier oai:myrepo:1234</code></pre><h2>MODULES</h2>
<ul> <li>Catmandu::Importer::OAI</li> <li>Catmandu::Store::OAI</li>
</ul> <h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;&lt;nicolas.steenlant at ugent.be&gt;&quot;</p> <h2>CONTRIBUTOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p>
<p>Jakob Voss, &quot;&lt;nichtich at cpan.org&gt;&quot;</p>
<p>Nicolas Franck, &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Ghent University Library</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
