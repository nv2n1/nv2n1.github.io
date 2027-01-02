---
title: "Chart::Clicker::Data::Series::HighLow(3)"
name: "chart-clicker-data-series-highlow"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-data-series-highlow/"
description: "Chart::Clicker::Data::Series::HighLow – Series data with additional attributes for High-Low charts"
---

<p>Chart::Clicker::Data::Series::HighLow – Series data with additional attributes for High-Low charts</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Data::Series::HighLow;
  my @keys = ();
  my @values = ();
  my @highs = ();
  my @lows = ();
  my @opens = ();
  my $series = Chart::Clicker::Data::Series::HighLow-&gt;new({
    keys    =&gt; \@keys,
    values  =&gt; \@values,
    highs   =&gt; \@highs,
    lows    =&gt; \@lows,
    opens   =&gt; \@opens
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Data::Series::HighLow is an extension of the Series class that provides storage for a three new variables called for use with the CandleStick renderer. The general idea is:</p>

<pre>  --- &lt;-- High
   |
   |
   -  &lt;-- max of Open, Value
  | |
  | |
   -  &lt;-- min of Open, Value
   |
   |
  --- &lt;-- Low
</pre> <h2>ATTRIBUTES</h2> <h3>highs</h3>
<p>Set/Get the highs for this series.</p> <h3>lows</h3>
<p>Set/Get the lows for this series.</p> <h3>opens</h3>
<p>Set/Get the opens for this series.</p> <h2>METHODS</h2> <h3>add_to_highs</h3>
<p>Adds a high to this series.</p> <h3>get_high ($index)</h3>
<p>Get a high by it's index.</p> <h3>high_count</h3>
<p>Gets the count of sizes in this series.</p> <h3>add_to_lows</h3>
<p>Adds a high to this series.</p> <h3>get_low ($index)</h3>
<p>Get a low by it's index.</p> <h3>low_count</h3>
<p>Gets the count of lows in this series.</p> <h3>add_to_opens</h3>
<p>Adds an open to this series.</p> <h3>get_open</h3>
<p>Get an open by it's index.</p> <h3>open_count</h3>
<p>Gets the count of opens in this series.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
