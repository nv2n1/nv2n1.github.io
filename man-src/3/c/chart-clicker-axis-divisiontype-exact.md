---
title: "Chart::Clicker::Axis::DivisionType::Exact(3)"
name: "chart-clicker-axis-divisiontype-exact"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-axis-divisiontype-exact/"
description: "Chart::Clicker::Axis::DivisionType::Exact – Divide axis in exact increments, linear scale."
---

<p>Chart::Clicker::Axis::DivisionType::Exact – Role describing how to divide data for Chart::Clicker::Axis</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Axis;
  my $axis = Chart::Clicker::Axis-&gt;new({
    tick_division_type  =&gt; 'Exact'
  });</code></pre><h2>DESCRIPTION</h2>
<p>Role describing how to divide data for Chart::Clicker::Axis.</p> <h2>NAME</h2>
<p>Chart::Clicker::Axis::DivisionType::Exact - Divide axis in exact increments, linear scale.</p> <h2>METHODS</h2> <h3>best_tick_size</h3>
<p>The tick division calculated by taking the range and dividing by the requested number of ticks.</p> <h3>divvy</h3>
<p>Divides the range up into exact division for Chart::Clicker::Axis.</p> <h2>AUTHOR</h2>
<p>Rod Taylor &lt;chartclicker@rbt.ca&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>LICENSE</h2>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
