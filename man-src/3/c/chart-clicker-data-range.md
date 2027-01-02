---
title: "Chart::Clicker::Data::Range(3)"
name: "chart-clicker-data-range"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-data-range/"
description: "Chart::Clicker::Data::Range – A range of Data"
---

<p>Chart::Clicker::Data::Range – A range of Data</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Data::Range;
  my $range = Chart::Clicker::Data::Range-&gt;new({
    lower =&gt; 1,
    upper =&gt; 10
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Data::Range implements a range of values.</p> <h2>ATTRIBUTES</h2> <h3>lower</h3>
<p>Set/Get the lower bound for this Range</p> <h3>max</h3>
<p>Set/Get the maximum value allowed for this Range. This value should only be set if you want to EXPLICITLY set the upper value.</p> <h3>min</h3>
<p>Set/Get the minimum value allowed for this Range. This value should only be set if you want to EXPLICITLY set the lower value.</p> <h3>upper</h3>
<p>Set/Get the upper bound for this Range</p> <h3>ticks</h3>
<p>The number of ticks to be displayed for this range.</p> <h2>METHODS</h2> <h3>add</h3>
<p>Adds the specified range to this one. The lower is reduced to that of the provided one if it is lower, and the upper is ADDED to this range's upper.</p> <h3>combine</h3>
<p>Combine this range with the specified so that this range encompasses the values specified. For example, adding a range with an upper-lower of 1-10 with one of 5-20 will result in a combined range of 1-20.</p> <h3>contains ($value)</h3>
<p>Returns true if supplied value falls within this range (inclusive). Otherwise returns false.</p> <h3>span</h3>
<p>Returns the span of this range, or UPPER - LOWER.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
