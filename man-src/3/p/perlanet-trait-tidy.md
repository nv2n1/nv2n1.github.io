---
title: "Perlanet::Trait::Tidy(3)"
name: "perlanet-trait-tidy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-trait-tidy/"
description: "Perlanet::Trait::Tidy – run posts through HTML::Tidy"
---

<p>Perlanet::Trait::Tidy – run posts through HTML::Tidy</p> <h2>SYNOPSIS</h2>
<pre><code>  my $perlanet = Perlanet-&gt;new_with_traits(
    traits =&gt; [ 'Perlanet::Trait::Tidy' ]
  );
  $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Before a post is added to the aggregated feed, it will be run through HTML::Tidy.</p> <h3>Configuring</h3>
<p>To configure the HTML::Tidy instance, you should override the &quot;_build_tidy&quot; method. This method takes no input, and returns a HTML::Tidy instance.</p> <h2>ATTRIBUTES</h2> <h3>tidy</h3>
<p>An instance of HTML::Tidy used to tidy the feed entry contents before outputting. For default settings see source..</p> <h2>AUTHOR</h2>
<p>Oliver Charles, &lt;oliver.g.charles@googlemail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
