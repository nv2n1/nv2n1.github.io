---
title: "Spreadsheet::WriteExcel::Chart::Scatter(3)"
name: "spreadsheet-writeexcel-chart-scatter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-writeexcel-chart-scatter/"
description: "Scatter – A writer class for Excel Scatter charts."
---

<p>Scatter – A writer class for Excel Scatter charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a Scatter chart using Spreadsheet::WriteExcel:</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new( 'chart.xls' );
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
<p>This module implements Scatter charts for Spreadsheet::WriteExcel. The chart object is created via the Workbook &quot;add_chart()&quot; method:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'scatter' );
</pre>
<p>Once the object is created it can be configured via the following methods that are common to all chart classes:</p>

<pre>    $chart-&gt;add_series();
    $chart-&gt;set_x_axis();
    $chart-&gt;set_y_axis();
    $chart-&gt;set_title();
</pre>
<p>These methods are explained in detail in Spreadsheet::WriteExcel::Chart. Class specific methods or settings, if any, are explained below.</p> <h2>Scatter Chart Methods</h2>
<p>There aren't currently any scatter chart specific methods. See the TODO section of Spreadsheet::WriteExcel::Chart.</p> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates most of the available features when creating a chart.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new( 'chart_scatter.xls' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $bold      = $workbook-&gt;add_format( bold =&gt; 1 );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Number', 'Sample 1', 'Sample 2' ];
    my $data = [
        [ 2, 3, 4, 5, 6, 7 ],
        [ 1, 4, 5, 2, 1, 5 ],
        [ 3, 6, 7, 5, 4, 3 ],
    ];
    $worksheet-&gt;write( 'A1', $headings, $bold );
    $worksheet-&gt;write( 'A2', $data );
    # Create a new chart object. In this case an embedded chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'scatter', embedded =&gt; 1 );
    # Configure the first series. (Sample 1)
    $chart-&gt;add_series(
        name       =&gt; 'Sample 1',
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
    );
    # Configure the second series. (Sample 2)
    $chart-&gt;add_series(
        name       =&gt; 'Sample 2',
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$C$2:$C$7',
    );
    # Add a chart title and some axis labels.
    $chart-&gt;set_title ( name =&gt; 'Results of sample analysis' );
    $chart-&gt;set_x_axis( name =&gt; 'Test number' );
    $chart-&gt;set_y_axis( name =&gt; 'Sample length (cm)' );
    # Insert the chart into the worksheet (with an offset).
    $worksheet-&gt;insert_chart( 'D2', $chart, 25, 10 );
    __END__
</pre> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMX, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
