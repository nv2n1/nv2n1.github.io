---
title: "Perlanet::Trait::TemplateToolkit(3)"
name: "perlanet-trait-templatetoolkit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlanet-trait-templatetoolkit/"
description: "Perlanet::Trait::TemplateToolkit – render the feed via a Template Toolkit template"
---

<p>Perlanet::Trait::TemplateToolkit – render the feed via a Template Toolkit template</p> <h2>SYNOPSIS</h2>
<pre><code>   my $perlanet = Perlanet-&gt;new_with_traits(
     traits =&gt; [ 'Perlanet::Trait::TemplateToolkit' ]
   );
   $perlanet-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Renders the aggregated set of feeds via a Template Toolkit template.</p> <h2>ATTRIBUTES</h2> <h3>template_input</h3>
<p>The Template Toolkit template to use as input</p> <h3>template_output</h3>
<p>The path to save the resulting output to</p> <h2>TEMPLATE TOOLKIT STASH</h2>
<p>The following are exported into your template:</p> <h3>feed</h3>
<p>A Perlanet::Feed that represents the aggregation of all posts</p> <h2>AUTHOR</h2>
<p>Oliver Charles, &lt;oliver.g.charles@googlemail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 by Magnum Solutions Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
