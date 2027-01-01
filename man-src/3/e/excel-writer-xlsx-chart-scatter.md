---
title: "Excel::Writer::XLSX::Chart::Scatter(3)"
name: "excel-writer-xlsx-chart-scatter"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-chart-scatter/"
description: "Scatter – A class for writing Excel Scatter charts."
---

<p>Scatter – A class for writing Excel Scatter charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a Scatter chart using Excel::Writer::XLSX:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $chart     = $workbook-&gt;add_chart( type =&gt; 'scatter' );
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
<p>This module implements Scatter charts for Excel::Writer::XLSX. The chart object is created via the Workbook add_chart() method:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'scatter' );
</pre>
<p>Once the object is created it can be configured via the following methods that are common to all chart classes:</p>

<pre>    $chart-&gt;add_series();
    $chart-&gt;set_x_axis();
    $chart-&gt;set_y_axis();
    $chart-&gt;set_title();
</pre>
<p>These methods are explained in detail in Excel::Writer::XLSX::Chart. Class specific methods or settings, if any, are explained below.</p> <h2>Scatter Chart Subtypes</h2>
<p>The &quot;Scatter&quot; chart module also supports the following sub-types:</p>

<pre>    markers_only (the default)
    straight_with_markers
    straight
    smooth_with_markers
    smooth
</pre>
<p>These can be specified at creation time via the add_chart() Worksheet method:</p>

<pre>    my $chart = $workbook-&gt;add_chart(
        type    =&gt; 'scatter',
        subtype =&gt; 'straight_with_markers'
    );
</pre> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates most of the available features when creating a chart.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart_scatter.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $bold      = $workbook-&gt;add_format( bold =&gt; 1 );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Number', 'Batch 1', 'Batch 2' ];
    my $data = [
        [ 2, 3, 4, 5, 6, 7 ],
        [ 10, 40, 50, 20, 10, 50 ],
        [ 30, 60, 70, 50, 40, 30 ],
    ];
    $worksheet-&gt;write( 'A1', $headings, $bold );
    $worksheet-&gt;write( 'A2', $data );
    # Create a new chart object. In this case an embedded chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'scatter', embedded =&gt; 1 );
    # Configure the first series.
    $chart-&gt;add_series(
        name       =&gt; '=Sheet1!$B$1',
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
    );
    # Configure second series. Note alternative use of array ref to define
    # ranges: [ $sheetname, $row_start, $row_end, $col_start, $col_end ].
    $chart-&gt;add_series(
        name       =&gt; '=Sheet1!$C$1',
        categories =&gt; [ 'Sheet1', 1, 6, 0, 0 ],
        values     =&gt; [ 'Sheet1', 1, 6, 2, 2 ],
    );
    # Add a chart title and some axis labels.
    $chart-&gt;set_title ( name =&gt; 'Results of sample analysis' );
    $chart-&gt;set_x_axis( name =&gt; 'Test number' );
    $chart-&gt;set_y_axis( name =&gt; 'Sample length (mm)' );
    # Set an Excel chart style. Colors with white outline and shadow.
    $chart-&gt;set_style( 10 );
    # Insert the chart into the worksheet (with an offset).
    $worksheet-&gt;insert_chart( 'D2', $chart, 25, 10 );
    __END__
</pre> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
