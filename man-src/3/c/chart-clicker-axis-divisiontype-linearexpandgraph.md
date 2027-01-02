---
title: "Chart::Clicker::Axis::DivisionType::LinearExpandGraph(3)"
name: "chart-clicker-axis-divisiontype-linearexpandgraph"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-axis-divisiontype-linearexpandgraph/"
description: "Chart::Clicker::Axis::DivisionType::LinearRounded – Nicely rounded segments on a linear scale."
---

<p>Chart::Clicker::Axis::DivisionType::LinearExpandGraph – Role describing how to divide data for Chart::Clicker::Axis</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Axis;
  my $axis = Chart::Clicker::Axis-&gt;new({
    tick_division_type  =&gt; 'LinearRounded'
  });</code></pre><h2>DESCRIPTION</h2>
<p>Role describing how to divide data for Chart::Clicker::Axis.</p> <h2>NAME</h2>
<p>Chart::Clicker::Axis::DivisionType::LinearRounded - Nicely rounded segments on a linear scale.</p> <h2>ATTRIBUTES</h2> <h3>tick_slop</h3>
<p>This setting determines whether to add a tick outside of the data. If the tick would be within the percentage of a ticks size specified here as a decimal (10% would be 0.1), then the tick will be added expanding the graph.</p> <h2>METHODS</h2> <h3>best_tick_size</h3>
<p>The tick division considered best for the approximate number of ticks requested and data within the range.</p> <h3>divvy</h3>
<p>Divides the range up into nicely rounded chunks for Chart::Clicker::Axis.</p> <h2>AUTHOR</h2>
<p>Rod Taylor &lt;chartclicker@rbt.ca&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
