---
title: "Chart::Clicker::Data::DataSet(3)"
name: "chart-clicker-data-dataset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-data-dataset/"
description: "Chart::Clicker::Data::DataSet – A collection of series"
---

<p>Chart::Clicker::Data::DataSet – A collection of series</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Data::DataSet;
  use Chart::Clicker::Data::Series;
  my @vals = (12, 19, 90, 4, 44, 3, 78, 87, 19, 5);
  my @keys = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
  my $series = Chart::Clicker::Data::Series-&gt;new({
    keys    =&gt; \@keys,
    values  =&gt; \@vals
  });
  my $ds = Chart::Clicker::Data::DataSet-&gt;new({
    series =&gt; [ $series ]
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Data::DataSet is a set of Series that are grouped for some logical reason or another. DatasSets can be associated with Renderers in the Chart. Unless you are doing something fancy like that you have no reason to use more than one in your chart.</p> <h3>max_key_count</h3>
<p>Get the number of keys in the longest series. This will be set automatically.</p> <h2>ATTRIBUTES</h2> <h3>context</h3>
<p>Set/Get the context this DataSet will be charted under.</p> <h3>domain</h3>
<p>Get the Range for the domain values</p> <h3>range</h3>
<p>Get the Range for the... range values...</p> <h3>series</h3>
<p>Set/Get the series for this DataSet</p> <h2>METHODS</h2> <h3>add_to_series</h3>
<p>Add a series to this dataset.</p> <h3>count</h3>
<p>Get the number of series in this dataset.</p> <h3>get_series ($index)</h3>
<p>Get the series at the specified index.</p> <h3>get_all_series_keys</h3>
<p>Returns an array of keys representing the union of all keys from all DataSets.</p> <h3>get_series_keys</h3>
<p>Returns the key at the specified position for every series in this DataSet.</p> <h3>get_series_values</h3>
<p>Returns the value at the specified position for every series in this DataSet as an ArrayRef.</p> <h3>get_series_values_for_key</h3>
<p>Returns the value for the specified key for every series in this DataSet as an ArrayRef.</p> <h3>largest_value_slice</h3>
<p>Finds the largest cumulative 'slice' in this dataset.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
