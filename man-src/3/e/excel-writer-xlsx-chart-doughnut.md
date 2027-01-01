---
title: "Excel::Writer::XLSX::Chart::Doughnut(3)"
name: "excel-writer-xlsx-chart-doughnut"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-chart-doughnut/"
description: "Doughnut – A class for writing Excel Doughnut charts."
---

<p>Doughnut – A class for writing Excel Doughnut charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a Doughnut chart using Excel::Writer::XLSX:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $chart     = $workbook-&gt;add_chart( type =&gt; 'doughnut' );
    # Configure the chart.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
    );
    # Add the worksheet data the chart refers to.
    my $data = [
        [ 'Category', 2, 3, 4, 5, 6, 7 ],
        [ 'Value',    1, 4, 5, 2, 1, 5 ],
    ];
    $worksheet-&gt;write( 'A1', $data );
    __END__</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Doughnut charts for Excel::Writer::XLSX. The chart object is created via the Workbook add_chart() method:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'doughnut' );
</pre>
<p>Once the object is created it can be configured via the following methods that are common to all chart classes:</p>

<pre>    $chart-&gt;add_series();
    $chart-&gt;set_title();
</pre>
<p>These methods are explained in detail in Excel::Writer::XLSX::Chart. Class specific methods or settings, if any, are explained below.</p> <h2>Doughnut Chart Methods</h2> <h3><b>set_rotation()</b></h3>
<p>The set_rotation() method is used to set the rotation of the first segment of a Pie/Doughnut chart. This has the effect of rotating the entire chart:</p>

<pre>    $chart-&gt;set_rotation( 90 );
</pre>
<p>The angle of rotation must be &quot;0 &lt;= rotation &lt;= 360&quot;.</p> <h3><b>set_hole_size()</b></h3>
<p>The set_hole_size() method is used to set the hole size of a Doughnut chart:</p>

<pre>    $chart-&gt;set_hole_size( 33 );
</pre>
<p>The the hole size must be a percentage in the range &quot;10 &lt;= size &lt;= 90&quot;.</p> <h3>User defined colors</h3>
<p>It is possible to define chart colors for most types of Excel::Writer::XLSX charts via the <b>add_series()</b> method. However, Pie/Doughnut charts are a special case since each segment is represented as a point so it is necessary to assign formatting to each point in the series:</p>

<pre>    $chart-&gt;add_series(
        values =&gt; '=Sheet1!$A$1:$A$3',
        points =&gt; [
            { fill =&gt; { color =&gt; '#FF0000' } },
            { fill =&gt; { color =&gt; '#CC0000' } },
            { fill =&gt; { color =&gt; '#990000' } },
        ],
    );
</pre>
<p>See the main Excel::Writer::XLSX::Chart documentation for more details.</p>
<p>Doughnut charts support leader lines:</p>

<pre>    $chart-&gt;add_series(
        name        =&gt; 'Doughnut sales data',
        categories  =&gt; [ 'Sheet1', 1, 3, 0, 0 ],
        values      =&gt; [ 'Sheet1', 1, 3, 1, 1 ],
        data_labels =&gt; {
            series_name  =&gt; 1,
            percentage   =&gt; 1,
            leader_lines =&gt; 1,
            position     =&gt; 'outside_end'
        },
    );
</pre>
<p>Note: Even when leader lines are turned on they aren't automatically visible in Excel or Excel::Writer::XLSX. Due to an Excel limitation (or design) leader lines only appear if the data label is moved manually or if the data labels are very close and need to be adjusted automatically.</p> <h3>Unsupported Methods</h3>
<p>A Doughnut chart doesn't have an X or Y axis so the following common chart methods are ignored.</p>

<pre>    $chart-&gt;set_x_axis();
    $chart-&gt;set_y_axis();
</pre> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates most of the available features when creating a chart.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart_doughnut.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $bold      = $workbook-&gt;add_format( bold =&gt; 1 );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Category', 'Values' ];
    my $data = [
        [ 'Glazed', 'Chocolate', 'Cream' ],
        [ 50,       35,          15      ],
    ];
    $worksheet-&gt;write( 'A1', $headings, $bold );
    $worksheet-&gt;write( 'A2', $data );
    # Create a new chart object. In this case an embedded chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'doughnut', embedded =&gt; 1 );
    # Configure the series. Note the use of the array ref to define ranges:
    # [ $sheetname, $row_start, $row_end, $col_start, $col_end ].
    $chart-&gt;add_series(
        name       =&gt; 'Doughnut sales data',
        categories =&gt; [ 'Sheet1', 1, 3, 0, 0 ],
        values     =&gt; [ 'Sheet1', 1, 3, 1, 1 ],
    );
    # Add a title.
    $chart-&gt;set_title( name =&gt; 'Popular Doughnut Types' );
    # Set an Excel chart style. Colors with white outline and shadow.
    $chart-&gt;set_style( 10 );
    # Insert the chart into the worksheet (with an offset).
    $worksheet-&gt;insert_chart( 'C2', $chart, 25, 10 );
    __END__
</pre> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
