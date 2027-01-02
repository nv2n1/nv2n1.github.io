---
title: "Chart::Clicker::Data::Series(3)"
name: "chart-clicker-data-series"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-data-series/"
description: "Chart::Clicker::Data::Series – A series of key, value pairs representing chart data"
---

<p>Chart::Clicker::Data::Series – A series of key, value pairs representing chart data</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Data::Series;
  my @keys = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
  my @values = (42, 25, 86, 23, 2, 19, 103, 12, 54, 9);
  my $series = Chart::Clicker::Data::Series-&gt;new({
    keys    =&gt; \@keys,
    value   =&gt; \@values
  });
  # Alternately, if you prefer
  my $series2 = Chart::Clicker::Data::Series-&gt;new({
    1  =&gt; 42,
    2  =&gt; 25,
    3  =&gt; 85,
    4  =&gt; 23,
    5  =&gt; 2,
    6  =&gt; 19,
    7  =&gt; 102,
    8  =&gt; 12,
    9  =&gt; 54,
    10 =&gt; 9
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Data::Series represents a series of values to be charted.</p>
<p>Despite the name (keys and values) it is expected that all keys and values will be numeric. Values is pretty obvious, but it is important that keys also be numeric, as otherwise we'd have no idea how to order the data.</p>
<p>If you want to use text labels for your domain's see Chart::Clicker::Axis's tick_labels method.</p> <h2>ATTRIBUTES</h2> <h3>keys</h3>
<p>Set/Get the keys for this series.</p> <h3>add_to_keys</h3>
<p>Adds a key to this series.</p> <h3>name</h3>
<p>Set/Get the name for this Series</p> <h3>range</h3>
<p>Returns the range for this series.</p> <h3>values</h3>
<p>Set/Get the values for this series.</p> <h2>METHODS</h2> <h3>key_count</h3>
<p>Get the count of keys in this series.</p> <h3>add_to_values</h3>
<p>Add a value to this series.</p> <h3>value_count</h3>
<p>Get the count of values in this series.</p> <h3>add_pair ($key, $value)</h3>
<p>Convenience method to add a single key and a single value to the series.</p> <h3>get_value_for_key ($key)</h3>
<p>Returns the value associated with the specified key. This is necessary because not all series will have values for every key.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
