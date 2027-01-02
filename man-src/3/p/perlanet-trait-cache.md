---
title: "Perlanet::Trait::Cache(3)"
name: "perlanet-trait-cache"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-trait-cache/"
description: "Perlanet::Trait::Cache – cache feeds with CHI"
---

<p>Perlanet::Trait::Cache – cache feeds with CHI</p> <h2>SYNOPSIS</h2>
<pre><code>   my $perlanet = Perlanet-&gt;new_with_traits(
      traits =&gt; [ 'Perlanet::Trait::Cache' ]
   );
   $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Every time a page is fetched it is cached first through CHI. This allows you to cache pages to a local disk for example, if the feed has not changed.</p> <h2>ATTRIBUTES</h2> <h3>cache</h3>
<p>The Chi cache object</p> <h2>AUTHOR</h2>
<p>Dave Cross, &lt;dave@perlhacks.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
