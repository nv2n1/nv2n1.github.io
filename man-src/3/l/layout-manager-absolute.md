---
title: "Layout::Manager::Absolute(3)"
name: "layout-manager-absolute"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager-absolute/"
description: "Layout::Manager::Absolute – No frills layout manager"
---

<p>Layout::Manager::Absolute – No frills layout manager</p> <h2>DESCRIPTION</h2>
<p>Does nothing. Expects that all components will be positioned already.</p> <h2>SYNOPSIS</h2>
<pre><code>  $cont-&gt;add_component($comp1);
  $cont-&gt;add_component($comp2);
  my $lm = Layout::Manager::Absolute-&gt;new;
  $lm-&gt;do_layout($cont);</code></pre><h2>METHODS</h2> <h3>do_layout</h3>
<p>Size and position the components in this layout.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
