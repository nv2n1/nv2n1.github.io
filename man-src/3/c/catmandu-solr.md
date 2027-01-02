---
title: "Catmandu::Solr(3)"
name: "catmandu-solr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-solr/"
description: "Catmandu::Solr – Catmandu modules for working with solr endpoints"
---

<p>Catmandu::Solr – Catmandu modules for working with solr endpoints</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Import data into Solr
    $ catmandu import JSON to Solr  &lt; data.json
    # Export data from ElasticSearch
    $ catmandu export Solr to JSON &gt; data.json
    # Export only one record
    $ catmandu export Solr --id 1234
    # Export using an Solr query
    $ catmandu export Solr --query "name:Recruitment OR name:college"
    # Export using a CQL query (needs a CQL mapping)
    $ catmandu export Solr --q "name any college"</code></pre><h2>AUTHOR</h2>
<p>Nicolas Steenlant, &quot;nicolas.steenlant at ugent.be&quot;</p>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p>
<p>Nicolas Franck, &quot;nicolas.franck at ugent.be&quot;</p> <h2>SYNOPSIS</h2>
<p>For documentation on these fixes see:</p>
<p>Catmandu::Store::Solr</p>
<p>Catmandu::Importer::Solr</p> <h2>SEE ALSO</h2>
<p>Catmandu::Store</p>
<p>Catmandu</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
