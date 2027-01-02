---
title: "Catmandu::Stat(3)"
name: "catmandu-stat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-stat/"
description: "Catmandu::Stat – Catmandu modules for working with statistical data"
---

<p>Catmandu::Stat – Catmandu modules for working with statistical data</p> <h2>SYNOPSIS</h2>
<pre><code>    # Calculate statistics on the availabity of the ISBN fields in the dataset
    cat data.json | catmandu convert JSON to Stat --fields isbn
    # Preprocess data and calculate statistics
    catmandu convert MARC to Stat --fix 'marc_map(020a,isbn)' --fields isbn &lt; data.mrc
    # Or in fix files
    # Calculate the mean of foo. E.g. foo =&gt; [1,2,3,4]
    stat_mean(foo)  # foo =&gt; '2.5'
    # Calculate the median of foo. E.g. foo =&gt; [1,2,3,4]
    stat_median(foo)  # foo =&gt; '2.5'
    # Calculate the standard deviation of foo. E.g. foo =&gt; [1,2,3,4]
    stat_stddev(foo)  # foo =&gt; '1.12'
    # Calculate the variance of foo. E.g. foo =&gt; [1,2,3,4]
    stat_variance(foo)  # foo =&gt; '1.25'</code></pre><h2>MODULES</h2>
<ul> <li>Catmandu::Exporter::Stat</li> <li>Catmandu::Fix::stat_mean</li> <li>Catmandu::Fix::stat_median</li> <li>Catmandu::Fix::stat_stddev</li> <li>Catmandu::Fix::stat_variance</li>
</ul> <h2>EXAMPLES</h2>
<p>The Catmandu::Stat distribution includes a CSV file on the Sacramento crime rate in January 2006, &quot;t/SacramentocrimeJanuary2006.csv&quot; also available at http://samplecsvs.s3.amazonaws.com/SacramentocrimeJanuary2006.csv</p>
<p>To view statistics on the fields available in this file type:</p>

<pre>    $ catmandu convert CSV to Stat &lt; t/SacramentocrimeJanuary2006.csv
    | name          | count | zeros | zeros% | min | max | mean | variance | stdev | uniq~ | uniq% | entropy   |
    |---------------|-------|-------|--------|-----|-----|------|----------|-------|-------|-------|-----------|
    | #             | 7584  |       |        |     |     |      |          |       |       |       |           |
    | address       | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 5425  | 71.5  | 12.4/12.4 |
    | beat          | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 20    | 0.3   | 4.3/12.9  |
    | cdatetime     | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 5071  | 66.9  | 12.3/12.3 |
    | crimedescr    | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 305   | 4.0   | 5.6/12.6  |
    | district      | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 6     | 0.1   | 2.6/12.9  |
    | grid          | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 537   | 7.1   | 7.8/9.9   |
    | latitude      | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 5288  | 69.7  | 12.4/12.4 |
    | longitude     | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 5295  | 69.8  | 12.4/12.4 |
    | ucr_ncic_code | 7584  | 0     | 0.0    | 1   | 1   | 1    | 0.0      | 0.0   | 88    | 1.2   | 4.1/12.9  |
</pre>
<p>The file has 7584 rows where and all the fields &quot;address&quot; to &quot;ucr_ncic_code&quot; contain values. Each field has only one value (no arrays available in the CSV file). The are 5492 unique addresses in the CSV file. The &quot;district&quot; field has the lowest entropy, most of its values are shared among many rows.</p> <h2>SEE ALSO</h2>
<p>Catmandu, Catmandu::Breaker,</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
