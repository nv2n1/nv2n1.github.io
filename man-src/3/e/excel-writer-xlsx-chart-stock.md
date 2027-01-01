---
title: "Excel::Writer::XLSX::Chart::Stock(3)"
name: "excel-writer-xlsx-chart-stock"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-chart-stock/"
description: "Stock – A class for writing Excel Stock charts."
---

<p>Stock – A class for writing Excel Stock charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a Stock chart using Excel::Writer::XLSX:</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $chart = $workbook-&gt;add_chart( type =&gt; 'stock' );
    # Add a series for each High-Low-Close.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$B$2:$B$6'
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$C$2:$C$6'
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$D$2:$D$6'
    );
    # Add the worksheet data the chart refers to.
    # ... See the full example below.
    __END__</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Stock charts for Excel::Writer::XLSX. The chart object is created via the Workbook add_chart() method:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'stock' );
</pre>
<p>Once the object is created it can be configured via the following methods that are common to all chart classes:</p>

<pre>    $chart-&gt;add_series();
    $chart-&gt;set_x_axis();
    $chart-&gt;set_y_axis();
    $chart-&gt;set_title();
</pre>
<p>These methods are explained in detail in Excel::Writer::XLSX::Chart. Class specific methods or settings, if any, are explained below.</p> <h2>Stock Chart Methods</h2>
<p>There aren't currently any stock chart specific methods. See the TODO section of Excel::Writer::XLSX::Chart.</p>
<p>The default Stock chart is a High-Low-Close chart. A series must be added for each of these data sources.</p> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates most of the available features when creating a Stock chart.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    use Excel::Writer::XLSX;
    my $workbook    = Excel::Writer::XLSX-&gt;new( 'chart_stock.xlsx' );
    my $worksheet   = $workbook-&gt;add_worksheet();
    my $bold        = $workbook-&gt;add_format( bold =&gt; 1 );
    my $date_format = $workbook-&gt;add_format( num_format =&gt; 'dd/mm/yyyy' );
    my $chart       = $workbook-&gt;add_chart( type =&gt; 'stock', embedded =&gt; 1 );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Date', 'High', 'Low', 'Close' ];
    my $data = [
        [ '2007-01-01T', '2007-01-02T', '2007-01-03T', '2007-01-04T', '2007-01-05T' ],
        [ 27.2,  25.03, 19.05, 20.34, 18.5 ],
        [ 23.49, 19.55, 15.12, 17.84, 16.34 ],
        [ 25.45, 23.05, 17.32, 20.45, 17.34 ],
    ];
    $worksheet-&gt;write( 'A1', $headings, $bold );
    for my $row ( 0 .. 4 ) {
        $worksheet-&gt;write_date_time( $row+1, 0, $data-&gt;[0]-&gt;[$row], $date_format );
        $worksheet-&gt;write( $row+1, 1, $data-&gt;[1]-&gt;[$row] );
        $worksheet-&gt;write( $row+1, 2, $data-&gt;[2]-&gt;[$row] );
        $worksheet-&gt;write( $row+1, 3, $data-&gt;[3]-&gt;[$row] );
    }
    $worksheet-&gt;set_column( 'A:D', 11 );
    # Add a series for each of the High-Low-Close columns.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$B$2:$B$6',
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$C$2:$C$6',
    );
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$6',
        values     =&gt; '=Sheet1!$D$2:$D$6',
    );
    # Add a chart title and some axis labels.
    $chart-&gt;set_title ( name =&gt; 'High-Low-Close', );
    $chart-&gt;set_x_axis( name =&gt; 'Date', );
    $chart-&gt;set_y_axis( name =&gt; 'Share price', );
    $worksheet-&gt;insert_chart( 'E9', $chart );
    __END__
</pre> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
