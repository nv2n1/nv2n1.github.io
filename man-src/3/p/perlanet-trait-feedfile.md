---
title: "Perlanet::Trait::FeedFile(3)"
name: "perlanet-trait-feedfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-trait-feedfile/"
description: "Perlanet::Trait::FeedFile – save the aggregated feed to a file"
---

<p>Perlanet::Trait::FeedFile – save the aggregated feed to a file</p> <h2>SYNOPSIS</h2>
<pre><code>   my $perlanet = Perlanet-&gt;new_with_traits(
     traits =&gt; [ 'Perlanet::Trait::FeedFile' ]
   );
   $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>When the aggregation is complete and the feed is being rendered, it will be saved to disk in XML format.</p> <h2>ATTRIBUTES</h2> <h3>feed_file</h3>
<p>The path to the file to save the feed to.</p> <h3>feed_format</h3>
<p>The format of the XML to use - may be RSS or Atom</p> <h2>AUTHOR</h2>
<p>Oliver Charles, &lt;oliver.g.charles@googlemail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
