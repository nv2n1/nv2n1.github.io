---
title: "Chart::Clicker::Decoration::Legend::Tabular(3)"
name: "chart-clicker-decoration-legend-tabular"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-decoration-legend-tabular/"
description: "Chart::Clicker::Decoration::Legend::Tabular – Tabular version of Legend"
---

<p>Chart::Clicker::Decoration::Legend::Tabular – Tabular version of Legend</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>    my $cc = Chart::Clicker-&gt;new;
    my $series1 = Chart::Clicker::Data::Series-&gt;new;
    my $series2 = Chart::Clicker::Data::Series-&gt;new;
    $cc-&gt;legend(Chart::Clicker::Decoration::Legend::Tabular-&gt;new(
        header =&gt; [ qw(Name Min Max) ],
        data =&gt; [
            [ min(@{ $series1-&gt;values }), max(@{ $series1-&gt;values }) ],
            [ min(@{ $series2-&gt;values }), max(@{ $series2-&gt;values }) ]
        ]
    ));</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Decoration::Legend::Tabular draws a legend on a Chart with tabular data display.</p>
<p>The Tabular legend is a legend with a few extra attributes that allow you to pass it data to display. The attributes are c&lt;header&gt; and c&lt;data&gt;. The &quot;header&quot; (optional) allows you to specify the strings to display at the top of the table and the &quot;data&quot; attribute allows you to pass in arrayrefs of strings for display aside each of the series.</p>
<p><b>Note</b>: The first string in the &quot;header&quot; arrayref should be the header for the column above the name of the series. This code does not do anything to verify that you've given the appropriate counts of data. It is expected that you will provide &quot;data&quot; with one arrayref for every series, each containing n elements. Having that, &quot;header&quot; will expect n + 1 elements with one for the series name and the remaining (n) matching the number of elements in each of &quot;data&quot;'s arrayrefs.</p> <h2>ATTRIBUTES</h2> <h3>border</h3>
<p>Set/Get this Legend's border.</p> <h3>color</h3>
<p>Set/Get the color to use as the foreground for the legend.</p> <h3>data</h3>
<p>Set/Get the data for this legend. Expects an arrayref of arrayrefs, with one inner arrayref for every series charted.</p> <h3>font</h3>
<p>Set/Get the font used for this legend's items.</p> <h3>header</h3>
<p>Set/Get the header data used for this legend. Expects an arrayref of Strings.</p> <h3>insets</h3>
<p>Set/Get this Legend's insets.</p> <h3>item_padding</h3>
<p>Set/Get the padding for this legend's items.</p> <h2>METHODS</h2> <h3>has_header</h3>
<p>Predicate returning true of this legend has a header, else 1.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
