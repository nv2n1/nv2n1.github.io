---
title: "Layout::Manager::Axis(3)"
name: "layout-manager-axis"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager-axis/"
description: "Layout::Manager::Axis – Compass-like resizing managers"
---

<p>Layout::Manager::Axis – Compass-like resizing managers</p> <h2>DESCRIPTION</h2>
<p>Axis is <i>very</i> similar to Compass with one exception: Components added to the east and west consume space on the sides of of the north and south.</p>
<p>Components at the north and south are resized when east and west components are added.</p>

<pre>  +--------------------------------+
  |  x  |        north       |  x  |
  +-----+--------------------+-----+
  |     |                    |     |
  |  w  |                    |  e  |
  |  e  |       center       |  a  |
  |  s  |                    |  s  |
  |  t  |                    |  t  |
  |     |                    |     |
  +-----+--------------------+-----+
  |  x  |      south         |  x  |
  +--------------------------------+
</pre>
<p>The <b>x</b> boxes above will effectively be dead-space. No components will occupy those areas.</p>
<p>Why, you ask? Some components (such as axes on a chart, for which this manager is named) need to be the <b>exact</b> same hight or with as the center component. If the chart area is represented by the center area and an axis is positioned to the west, it needs to know how big the center is to accurately draw tick marks.</p> <h2>SYNOPSIS</h2>
<pre><code>  $cont-&gt;add_component($comp1, 'north');
  $cont-&gt;add_component($comp2, 'east');
  my $lm = Layout::Manager::Axis-&gt;new;
  $lm-&gt;do_layout($cont);</code></pre><h2>POSITIONING</h2>
<p>When you add a component with <i>add_component</i> the second argument should be one of: north, south, east, west or center. Case doesn't matter. You can also just provide the first letter of the word and it will do the same thing.</p> <h2>METHODS</h2> <h3>do_layout</h3>
<p>Size and position the components in this layout.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 - 2010 Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
