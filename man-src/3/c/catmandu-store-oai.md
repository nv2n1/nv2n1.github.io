---
title: "Catmandu::Store::OAI(3)"
name: "catmandu-store-oai"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-oai/"
description: "Catmandu::Store::OAI – A Catmandu store backed by OAI-PMH"
---

<p>Catmandu::Store::OAI – A Catmandu store backed by OAI-PMH</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Export data from OAI
    $ catmandu export OAI --url http://somewhere.org/oai to JSON &gt; data.json
    # Export only one record
    $ catmandu export OAI --url http://somewhere.org/oai --id 1234
    # Export from a set
    $ catmandu export OAI --url http://somewhere.org/oai --bag fulltext
    # From Perl
    use Catmandu;
    my $store = Catmandu-&gt;store('OAI', url =&gt; ' http://somewhere.org/oai ');
    # All bags are iterators
    $store-&gt;bag-&gt;each(sub { ... });
    $store-&gt;bag-&gt;take(10)-&gt;each(sub { ... });
    my $rec = $store-&gt;bag-&gt;get('1234');</code></pre><h2>METHODS</h2> <h3>new(url =&gt; $url , metadataPrefix =&gt; $metadataPrefix , handler =&gt; $handler)</h3>
<p>Create a new Catmandu::Store::OAI store connected to baseURL $url.</p> <h2>INHERITED METHODS</h2>
<p>This Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Store</dt> 

</dl>
<p>Each Catmandu::Bag in this Catmandu::Store implements:</p>
<dl> 
<dt>Catmandu::Bag</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Store , Catmandu::Importer::OAI</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;patrick.hochstenbach at ugent.be&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
