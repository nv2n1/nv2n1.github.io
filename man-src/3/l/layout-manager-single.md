---
title: "Layout::Manager::Single(3)"
name: "layout-manager-single"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager-single/"
description: "Layout::Manager::Single – One-size vertical layout manager"
---

<p>Layout::Manager::Single – One-size vertical layout manager</p> <h2>DESCRIPTION</h2>
<p>Lays out all components in a single position. All components are set to the height and width of the container and positioned at the offsets. This basically stacks them all vertically.</p> <h2>SYNOPSIS</h2>
<pre><code>  $cont-&gt;add_component($comp1);
  $cont-&gt;add_component($comp2);
  my $lm = Layout::Manager::Single-&gt;new();
  $lm-&gt;do_layout($cont);</code></pre><h2>METHODS</h2> <h3>do_layout</h3>
<p>Size and position the components in this layout.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 - 2010 by Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
