---
title: "Spreadsheet::WriteExcel::Chart::Stock(3)"
name: "spreadsheet-writeexcel-chart-stock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-writeexcel-chart-stock/"
description: "Stock – A writer class for Excel Stock charts."
---

<p>Stock – A writer class for Excel Stock charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a Stock chart using Spreadsheet::WriteExcel:</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new( 'chart.xls' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $chart     = $workbook-&gt;add_chart( type =&gt; 'stock' );
    # Add a series for each Open-High-Low-Close.
    $chart-&gt;add_series( categories =&gt; '=Sheet1!$A$2:$A$6', values =&gt; '=Sheet1!$B$2:$B$6' );
    $chart-&gt;add_series( categories =&gt; '=Sheet1!$A$2:$A$6', values =&gt; '=Sheet1!$C$2:$C$6' );
    $chart-&gt;add_series( categories =&gt; '=Sheet1!$A$2:$A$6', values =&gt; '=Sheet1!$D$2:$D$6' );
    $chart-&gt;add_series( categories =&gt; '=Sheet1!$A$2:$A$6', values =&gt; '=Sheet1!$E$2:$E$6' );
    # Add the worksheet data the chart refers to.
    # ... See the full example below.
    __END__</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Stock charts for Spreadsheet::WriteExcel. The chart object is created via the Workbook &quot;add_chart()&quot; method:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'stock' );
</pre>
<p>Once the object is created it can be configured via the following methods that are common to all chart classes:</p>

<pre>    $chart-&gt;add_series();
    $chart-&gt;set_x_axis();
    $chart-&gt;set_y_axis();
    $chart-&gt;set_title();
</pre>
<p>These methods are explained in detail in Spreadsheet::WriteExcel::Chart. Class specific methods or settings, if any, are explained below.</p> <h2>Stock Chart Methods</h2>
<p>There aren't currently any stock chart specific methods. See the TODO section of Spreadsheet::WriteExcel::Chart.</p>
<p>The default Stock chart is an Open-High-Low-Close chart. A series must be added for each of these data sources.</p>
<p>The default Stock chart is in black and white. User defined colours will be added at a later stage.</p> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates most of the available features when creating a Stock chart.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook    = Spreadsheet::WriteExcel-&gt;new( 'chart_stock_ex.xls' );
    my $worksheet   = $workbook-&gt;add_worksheet();
    my $bold        = $workbook-&gt;add_format( bold =&gt; 1 );
    my $date_format = $workbook-&gt;add_format( num_format =&gt; 'dd/mm/yyyy' );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Date', 'Open', 'High', 'Low', 'Close' ];
    my @data = (
        [ '2009-08-23', 110.75, 113.48, 109.05, 109.40 ],
        [ '2009-08-24', 111.24, 111.60, 103.57, 104.87 ],
        [ '2009-08-25', 104.96, 108.00, 103.88, 106.00 ],
        [ '2009-08-26', 104.95, 107.95, 104.66, 107.91 ],
        [ '2009-08-27', 108.10, 108.62, 105.69, 106.15 ],
    );
    $worksheet-&gt;write( 'A1', $headings, $bold );
    my $row = 1;
    for my $data ( @data ) {
        $worksheet-&gt;write( $row, 0, $data-&gt;[0], $date_format );
        $worksheet-&gt;write( $row, 1, $data-&gt;[1] );
        $worksheet-&gt;write( $row, 2, $data-&gt;[2] );
        $worksheet-&gt;write( $row, 3, $data-&gt;[3] );
        $worksheet-&gt;write( $row, 4, $data-&gt;[4] );
        $row++;
    }
    # Create a new chart object. In this case an embedded chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'stock', embedded =&gt; 1 );
    # Add a series for each of the Open-High-Low-Close columns.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$B$2:$B$6',
        name       =&gt; 'Open',
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$C$2:$C$6',
        name       =&gt; 'High',
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$D$2:$D$6',
        name       =&gt; 'Low',
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$E$2:$E$6',
        name       =&gt; 'Close',
    );
    # Add a chart title and some axis labels.
    $chart-&gt;set_title( name =&gt; 'Open-High-Low-Close', );
    $chart-&gt;set_x_axis( name =&gt; 'Date', );
    $chart-&gt;set_y_axis( name =&gt; 'Share price', );
    # Insert the chart into the worksheet (with an offset).
    $worksheet-&gt;insert_chart( 'F2', $chart, 25, 10 );
    __END__
</pre> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMX, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
