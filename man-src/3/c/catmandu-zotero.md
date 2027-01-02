---
title: "Catmandu::Zotero(3)"
name: "catmandu-zotero"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-zotero/"
description: "Catmandu::Zotero – Catmandu modules for working with Zotero web"
---

<p>Catmandu::Zotero – Catmandu modules for working with Zotero web</p> <h2>SYNOPSIS</h2>
<pre><code>  # From the command line
  $ catmandu convert Zotero --userID &lt;userID&gt; to JSON
  $ catmandu convert Zotero --groupID &lt;groupID&gt; to JSON
  
  # From Perl
  use Catmandu;
  my $importer = Catmandu-&gt;importer('Zotero', userID =&gt; '...');
  $importer-&gt;each(sub {
           my $item = shift;
           print "%s %s\n", $item-&gt;{_id} , $item-&gt;{title}-&gt;[0];
  });</code></pre><h2>MODULES</h2>
<dl> 
<dt>•</dt> 
<dd>Catmandu::Importer::Zotero</dd>
</dl> <h2>EXAMPLES</h2>
<p>See &lt;https://github.com/LibreCat/Catmandu-Zotero/tree/master/example/zotero_marc.fix&gt; for an use case how to transform a Zotero library into a MARCXML dump:</p>

<pre>    $ catmandu convert Zotero --groupID &lt;key&gt; to MARC --type XML --fix zotero.fix
</pre> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p> <h3>CONTRIBUTORS</h3>
<p>Jakob Voss, &quot;voss at gbv.de&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Patrick Hochstenbach</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
