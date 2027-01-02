---
title: "Chart::Clicker::Data::Series::Size(3)"
name: "chart-clicker-data-series-size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-data-series-size/"
description: "Chart::Clicker::Data::Series::Size – Chart data with additional attributes for Size charts"
---

<p>Chart::Clicker::Data::Series::Size – Chart data with additional attributes for Size charts</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Data::Series::Size;
  my @keys = ();
  my @values = ();
  my @sizes = ();
  my $series = Chart::Clicker::Data::Series::Size-&gt;new({
    keys    =&gt; \@keys,
    values  =&gt; \@values,
    sizes   =&gt; \@sizes
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Data::Series::Size is an extension of the Series class that provides storage for a third variable called the size. This is useful for the Bubble renderer.</p> <h2>ATTRIBUTES</h2> <h3>sizes</h3>
<p>Set/Get the sizes for this series.</p> <h3>max_size</h3>
<p>Gets the largest value from this Series' &quot;sizes&quot;.</p> <h3>min_size</h3>
<p>Gets the smallest value from this Series' &quot;sizes&quot;.</p> <h2>METHODS</h2> <h3>add_to_sizes</h3>
<p>Adds a size to this series.</p> <h3>get_size</h3>
<p>Get a size by it's index.</p> <h3>size_count</h3>
<p>Gets the count of sizes in this series.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
