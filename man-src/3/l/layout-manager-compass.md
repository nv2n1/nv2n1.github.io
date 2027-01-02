---
title: "Layout::Manager::Compass(3)"
name: "layout-manager-compass"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager-compass/"
description: "Layout::Manager::Compass – Compass based layout"
---

<p>Layout::Manager::Compass – Compass based layout</p> <h2>DESCRIPTION</h2>
<p>Layout::Manager::Compass is a layout manager that takes hints based on the four cardinal directions (north, east, south and west) plus a center area that takes up all remaining space (vertically).</p>
<p>In other words, the center area will expand to take up all space that is NOT used by components placed at the edges. Components at the north and south edges will take up the full width of the container.</p>

<pre>  +--------------------------------+
  |              north             |
  +-----+--------------------+-----+
  |     |                    |     |
  |  w  |                    |  e  |
  |  e  |       center       |  a  |
  |  s  |                    |  s  |
  |  t  |                    |  t  |
  |     |                    |     |
  +-----+--------------------+-----+
  |              south             |
  +--------------------------------+
</pre>
<p>Components are placed in the order they are added. If two items are added to the 'north' position then the first item will be rendered above the second. The height of the north edge will equal the height of both components combined.</p>
<p>Items in the center split the available space, heightwise. Two center components will each take up 50% of the available height and 100% of the available width.</p>
<p>Compass is basically an implementation of Java's BorderLayout &lt;http://java.sun.com/docs/books/tutorial/uiswing/layout/border.html&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>  $cont-&gt;add_component($comp1, 'north');
  $cont-&gt;add_component($comp2, 'east');
  my $lm = Layout::Manager::Compass-&gt;new;
  $lm-&gt;do_layout($cont);</code></pre><h2>POSITIONING</h2>
<p>When you add a component with <i>add_component</i> the second argument should be one of: <b>north</b>, <b>south</b>, <b>east</b>, <b>west</b> or <b>center</b>. Case doesn't matter. You can also just provide the first letter of the word and it will do the same thing.</p> <h2>METHODS</h2> <h3>do_layout</h3>
<p>Size and position the components in this layout.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 - 2010 Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
