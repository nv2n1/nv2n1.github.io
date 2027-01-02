---
title: "Layout::Manager::Grid(3)"
name: "layout-manager-grid"
section: "3"
letter: "l"
url: "/docs/linux/man/3-layout-manager-grid/"
description: "Layout::Manager::Grid – Simple grid-based layout manager."
---

<p>Layout::Manager::Grid – Simple grid-based layout manager.</p> <h2>DESCRIPTION</h2>
<p>Layout::Manager::Grid is a layout manager places components into evenly divided cells.</p>
<p>When you instantiate a Grid manager, you must supply it with a count of how many rows and columns it will have. For example, a Grid with 1 column and 2 rows would look like:</p>

<pre>  +--------------------------------+
  |                                |
  |           component 1          |
  |                                |
  +--------------------------------+
  |                                |
  |           component 2          |
  |                                |
  +--------------------------------+
</pre>
<p>The container is divided into as many &lt;rows&gt; * &lt;columns&gt; cells, with each taking up an equal amount of space. A grid with 3 columns and 2 rows would create 6 cells that consume 33% of the width and 50% of the height.</p>
<p>Components are placed by specifying the cell they reside in via the row and column number.</p>

<pre>  $container-&gt;add_component($comp, { row =&gt; 0, column =&gt; 3 });
  $container-&gt;add_component($comp, { row =&gt; 0, column =&gt; 2, height =&gt; 2 });
</pre>
<p>Optionally, you may choose to override the default &quot;width&quot; or &quot;height&quot; of 1. Setting it to a something else will cause the component to consume that many rows or columns worth of space.</p>
<p>Grid is similar to Java's GridLayout &lt;http://java.sun.com/docs/books/tutorial/uiswing/layout/grid.html&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>  $cont-&gt;add_component($comp1, { row =&gt; 0, column =&gt; 1 });
  $cont-&gt;add_component($comp2, { row =&gt; 0, column =&gt; 2 });
  my $lm = Layout::Manager::Grid-&gt;new(rows =&gt; 1, columns =&gt; 2);
  $lm-&gt;do_layout($con);</code></pre><h3>DYNAMIC SIZING</h3><p>If the container that the Grid is manging does not have one or both of it's dimensions set, Grid will compute the appropriate sizes. The simple way for me to avoid writing a long explanation is to say it works similar to HTML tables. Rows will become as big as their biggest consituent, as will columns. It is common to add a Grid-managed component to a scene with only one of it's dimensions set.</p><h2>ATTRIBUTES</h2> <h3>columns</h3>
<p>The number of columns in this Grid.</p> <h3>rows</h3>
<p>The number of rows in this Grid.</p> <h2>METHODS</h2> <h3>do_layout</h3>
<p>Size and position the components in this layout.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 - 2010 Cory G Watson</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
