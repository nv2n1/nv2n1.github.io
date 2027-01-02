---
title: "Layout::Manager::Flow(3)"
name: "layout-manager-flow"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager-flow/"
description: "Layout::Manager::Flow – Directional layout manager"
---

<p>Layout::Manager::Flow – Directional layout manager</p> <h2>DESCRIPTION</h2>
<p>Layout::Manager::Flow is a layout manager that anchors components in one of the four cardinal directions.</p>
<p>When you instantiate a Flow manager, you may supply it with an anchor value which may be one of north, south, east or west. The example below shows how the default anchor value of north works when you add two components.</p>

<pre>                 north
  +--------------------------------+
  |           component 1          |
  +--------------------------------+
  |           component 2          |
  +--------------------------------+
  |                                |
  |                                |
  |                                |
  +--------------------------------+
</pre>
<p>Components are placed in the order they are added. If two items are added with a 'north' anchor then the first item will be rendered above the second. Components will be expanded to take up all space perpendicular to their anchor. North and south will expand widths while east and west will expand heights.</p>
<p>Flow is similar to Java's FlowLayout &lt;http://java.sun.com/docs/books/tutorial/uiswing/layout/flow.html&gt;. It does not, however, center components. This features may be added in the future if they are needed.</p> <h2>SYNOPSIS</h2>
<pre><code>  $cont-&gt;add_component($comp1);
  $cont-&gt;add_component($comp2);
  my $lm = Layout::Manager::Flow-&gt;new(anchor =&gt; 'north');
  $lm-&gt;do_layout($cont);</code></pre><h2>ATTRIBUTES</h2> <h3>anchor</h3>
<p>The direction this manager is anchored. Valid values are north, south, east and west.</p> <h3>used</h3>
<p>Returns the amount of space used an arrayref in the form of &quot;[ $width, $height ]&quot;.</p> <h3>wrap</h3>
<p>If set to a true value, then component will be 'wrapped' when they do not fit. <b>This currently only works for East and West anchored layouts.</b></p> <h2>METHODS</h2> <h3>do_layout</h3>
<p>Size and position the components in this layout.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 by Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
