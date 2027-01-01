---
title: "Excel::Writer::XLSX::Chart(3)"
name: "excel-writer-xlsx-chart"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-chart/"
description: "Chart – A class for writing Excel Charts."
---

<p>Chart – A class for writing Excel Charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a chart using Excel::Writer::XLSX:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # Add the worksheet data the chart refers to.
    my $data = [
        [ 'Category', 2, 3, 4, 5, 6, 7 ],
        [ 'Value',    1, 4, 5, 2, 1, 5 ],
    ];
    $worksheet-&gt;write( 'A1', $data );
    # Add a worksheet chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'column' );
    # Configure the chart.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
    );
    $workbook-&gt;close();
    __END__</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Chart&quot; module is an abstract base class for modules that implement charts in Excel::Writer::XLSX. The information below is applicable to all of the available subclasses.</p>
<p>The &quot;Chart&quot; module isn't used directly. A chart object is created via the Workbook add_chart() method where the chart type is specified:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'column' );
</pre>
<p>Currently the supported chart types are:</p>
<ul> <li>&quot;area&quot; <p>Creates an Area (filled line) style chart. See Excel::Writer::XLSX::Chart::Area.</p> </li> <li>&quot;bar&quot; <p>Creates a Bar style (transposed histogram) chart. See Excel::Writer::XLSX::Chart::Bar.</p> </li> <li>&quot;column&quot; <p>Creates a column style (histogram) chart. See Excel::Writer::XLSX::Chart::Column.</p> </li> <li>&quot;line&quot; <p>Creates a Line style chart. See Excel::Writer::XLSX::Chart::Line.</p> </li> <li>&quot;pie&quot; <p>Creates a Pie style chart. See Excel::Writer::XLSX::Chart::Pie.</p> </li> <li>&quot;doughnut&quot; <p>Creates a Doughnut style chart. See Excel::Writer::XLSX::Chart::Doughnut.</p> </li> <li>&quot;scatter&quot; <p>Creates a Scatter style chart. See Excel::Writer::XLSX::Chart::Scatter.</p> </li> <li>&quot;stock&quot; <p>Creates a Stock style chart. See Excel::Writer::XLSX::Chart::Stock.</p> </li> <li>&quot;radar&quot; <p>Creates a Radar style chart. See Excel::Writer::XLSX::Chart::Radar.</p> </li>
</ul>
<p>Chart subtypes are also supported in some cases:</p>

<pre>    $workbook-&gt;add_chart( type =&gt; 'bar', subtype =&gt; 'stacked' );
</pre>
<p>The currently available subtypes are:</p>

<pre>    area
        stacked
        percent_stacked
    bar
        stacked
        percent_stacked
    column
        stacked
        percent_stacked
    scatter
        straight_with_markers
        straight
        smooth_with_markers
        smooth
    line
        stacked
        percent_stacked
    radar
        with_markers
        filled
</pre> <h2>CHART METHODS</h2>
<p>Methods that are common to all chart types are documented below. See the documentation for each of the above chart modules for chart specific information.</p> <h3><b>add_series()</b></h3>
<p>In an Excel chart a &quot;series&quot; is a collection of information such as values, X axis labels and the formatting that define which data is plotted.</p>
<p>With an Excel::Writer::XLSX chart object the add_series() method is used to set the properties for a series:</p>

<pre>    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$10', # Optional.
        values     =&gt; '=Sheet1!$B$2:$B$10', # Required.
        line       =&gt; { color =&gt; 'blue' },
    );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;values&quot; <p>This is the most important property of a series and must be set for every chart object. It links the chart with the worksheet data that it displays. A formula or array ref can be used for the data range, see below.</p> </li> <li>&quot;categories&quot; <p>This sets the chart category labels. The category is more or less the same as the X axis. In most chart types the &quot;categories&quot; property is optional and the chart will just assume a sequential series from &quot;1 .. n&quot;.</p> </li> <li>&quot;name&quot; <p>Set the name for the series. The name is displayed in the chart legend and in the formula bar. The name property is optional and if it isn't supplied it will default to &quot;Series 1 .. n&quot;.</p> </li> <li>&quot;line&quot; <p>Set the properties of the series line type such as colour and width. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;border&quot; <p>Set the border properties of the series such as colour and style. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;fill&quot; <p>Set the fill properties of the series such as colour. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;pattern&quot; <p>Set the pattern properties of the series. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;gradient&quot; <p>Set the gradient properties of the series. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;marker&quot; <p>Set the properties of the series marker such as style and colour. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;trendline&quot; <p>Set the properties of the series trendline such as linear, polynomial and moving average types. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;smooth&quot; <p>The &quot;smooth&quot; option is used to set the smooth property of a line series. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;y_error_bars&quot; <p>Set vertical error bounds for a chart series. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;x_error_bars&quot; <p>Set horizontal error bounds for a chart series. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;data_labels&quot; <p>Set data labels for the series. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;points&quot; <p>Set properties for individual points in a series. See the &quot;SERIES OPTIONS&quot; section below.</p> </li> <li>&quot;invert_if_negative&quot; <p>Invert the fill colour for negative values. Usually only applicable to column and bar charts.</p> </li> <li>&quot;overlap&quot; <p>Set the overlap between series in a Bar/Column chart. The range is +/- 100. Default is 0.</p>  <pre>    overlap =&gt; 20,
    </pre> <p>Note, it is only necessary to apply this property to one series of the chart.</p> </li> <li>&quot;gap&quot; <p>Set the gap between series in a Bar/Column chart. The range is 0 to 500. Default is 150.</p>  <pre>    gap =&gt; 200,
    </pre> <p>Note, it is only necessary to apply this property to one series of the chart.</p> </li>
</ul>
<p>The &quot;categories&quot; and &quot;values&quot; can take either a range formula such as &quot;=Sheet1!$A$2:$A$7&quot; or, more usefully when generating the range programmatically, an array ref with zero indexed row/column values:</p>

<pre>     [ $sheetname, $row_start, $row_end, $col_start, $col_end ]
</pre>
<p>The following are equivalent:</p>

<pre>    $chart-&gt;add_series( categories =&gt; '=Sheet1!$A$2:$A$7'      ); # Same as ...
    $chart-&gt;add_series( categories =&gt; [ 'Sheet1', 1, 6, 0, 0 ] ); # Zero-indexed.
</pre>
<p>You can add more than one series to a chart. In fact, some chart types such as &quot;stock&quot; require it. The series numbering and order in the Excel chart will be the same as the order in which they are added in Excel::Writer::XLSX.</p>

<pre>    # Add the first series.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
        name       =&gt; 'Test data series 1',
    );
    # Add another series. Same categories. Different range values.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$C$2:$C$7',
        name       =&gt; 'Test data series 2',
    );
</pre>
<p>It is also possible to specify non-contiguous ranges:</p>

<pre>    $chart-&gt;add_series(
        categories      =&gt; '=(Sheet1!$A$1:$A$9,Sheet1!$A$14:$A$25)',
        values          =&gt; '=(Sheet1!$B$1:$B$9,Sheet1!$B$14:$B$25)',
    );
</pre> <h3><b>set_x_axis()</b></h3>
<p>The set_x_axis() method is used to set properties of the X axis.</p>

<pre>    $chart-&gt;set_x_axis( name =&gt; 'Quarterly results' );
</pre>
<p>The properties that can be set are:</p>

<pre>    name
    name_font
    name_layout
    name_line
    name_fill
    name_pattern
    name_gradient
    num_format
    num_font
    line
    fill
    pattern
    gradient
    min
    max
    minor_unit
    major_unit
    interval_unit
    interval_tick
    crossing
    reverse
    position_axis
    log_base
    label_position
    major_gridlines
    minor_gridlines
    visible
    date_axis
    text_axis
    minor_unit_type
    major_unit_type
    minor_tick_mark
    major_tick_mark
    display_units
    display_units_visible
</pre>
<p>These are explained below. Some properties are only applicable to value or category axes, as indicated. See &quot;Value and Category Axes&quot; for an explanation of Excel's distinction between the axis types.</p>
<ul> <li>&quot;name&quot; <p>Set the name (title or caption) for the axis. The name is displayed below the X axis. The &quot;name&quot; property is optional. The default is to have no axis name. (Applicable to category and value axes).</p>  <pre>    $chart-&gt;set_x_axis( name =&gt; 'Quarterly results' );
    </pre> <p>The name can also be a formula such as &quot;=Sheet1!$A$1&quot;.</p> </li> <li>&quot;name_font&quot; <p>Set the font properties for the axis title. (Applicable to category and value axes).</p>  <pre>    $chart-&gt;set_x_axis( name_font =&gt; { name =&gt; 'Arial', size =&gt; 10 } );
    </pre> </li> <li>&quot;name_layout&quot; <p>Set the &quot;(x, y)&quot; position of the axis caption in chart relative units. (Applicable to category and value axes).</p>  <pre>    $chart-&gt;set_x_axis(
        name        =&gt; 'X axis',
        name_layout =&gt; {
            x =&gt; 0.34,
            y =&gt; 0.85,
        }
    );
    </pre> <p>See the &quot;CHART LAYOUT&quot; section below.</p> </li> <li>&quot;num_font&quot; <p>Set the font properties for the axis numbers. (Applicable to category and value axes).</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { bold =&gt; 1, italic =&gt; 1 } );
    </pre> <p>See the &quot;CHART FONTS&quot; section below.</p> </li> <li>&quot;num_format&quot; <p>Set the number format for the axis. (Applicable to category and value axes).</p>  <pre>    $chart-&gt;set_x_axis( num_format =&gt; '#,##0.00' );
    $chart-&gt;set_y_axis( num_format =&gt; '0.00%'    );
    </pre> <p>The number format is similar to the Worksheet Cell Format &quot;num_format&quot; apart from the fact that a format index cannot be used. The explicit format string must be used as shown above. See &quot;<b>set_num_format()</b>&quot; in Excel::Writer::XLSX for more information.</p> </li> <li>&quot;line&quot; <p>Set the properties of the axis line/border type such as colour and width. See the &quot;CHART FORMATTING&quot; section below.</p>  <pre>    $chart-&gt;set_x_axis( line =&gt; { none =&gt; 1 });
    </pre> </li> <li>&quot;fill&quot; <p>Set the fill properties of the axis. See the &quot;CHART FORMATTING&quot; section below. Note, in Excel the axis fill is applied to the area of the numbers of the axis and not to the area of the axis bounding box. That background is set from the chartarea fill.</p> </li> <li>&quot;pattern&quot; <p>Set the pattern properties of the axis. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;gradient&quot; <p>Set the gradient properties of the axis. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;name_line&quot; <p>Set the properties of the axis title/name line/border. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;name_fill&quot; <p>Set the fill properties of the axis title/name. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;name_pattern&quot; <p>Set the pattern properties of the axis title/name. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;name_gradient&quot; <p>Set the gradient properties of the axis title/name. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;min&quot; <p>Set the minimum value for the axis range. (Applicable to value axes only.)</p>  <pre>    $chart-&gt;set_x_axis( min =&gt; 20 );
    </pre> </li> <li>&quot;max&quot; <p>Set the maximum value for the axis range. (Applicable to value axes only.)</p>  <pre>    $chart-&gt;set_x_axis( max =&gt; 80 );
    </pre> </li> <li>&quot;minor_unit&quot; <p>Set the increment of the minor units in the axis range. (Applicable to value axes only.)</p>  <pre>    $chart-&gt;set_x_axis( minor_unit =&gt; 0.4 );
    </pre> </li> <li>&quot;major_unit&quot; <p>Set the increment of the major units in the axis range. (Applicable to value axes only.)</p>  <pre>    $chart-&gt;set_x_axis( major_unit =&gt; 2 );
    </pre> </li> <li>&quot;interval_unit&quot; <p>Set the interval unit for a category axis. (Applicable to category axes only.)</p>  <pre>    $chart-&gt;set_x_axis( interval_unit =&gt; 2 );
    </pre> </li> <li>&quot;interval_tick&quot; <p>Set the tick interval for a category axis. (Applicable to category axes only.)</p>  <pre>    $chart-&gt;set_x_axis( interval_tick =&gt; 4 );
    </pre> </li> <li>&quot;crossing&quot; <p>Set the position where the y axis will cross the x axis. (Applicable to category and value axes.)</p> <p>The &quot;crossing&quot; value can either be a numeric value or the strings 'max' or 'min' to set the crossing at the maximum/minimum axis value.</p>  <pre>    $chart-&gt;set_x_axis( crossing =&gt; 3 );
    # or
    $chart-&gt;set_x_axis( crossing =&gt; 'max' );
    </pre> <p><b>For category axes the numeric value must be an integer</b> to represent the category number that the axis crosses at. For value axes it can have any value associated with the axis.</p> <p>If crossing is omitted (the default) the crossing will be set automatically by Excel based on the chart data.</p> </li> <li>&quot;position_axis&quot; <p>Position the axis on or between the axis tick marks. (Applicable to category axes only.)</p> <p>There are two allowable values &quot;on_tick&quot; and &quot;between&quot;:</p>  <pre>    $chart-&gt;set_x_axis( position_axis =&gt; 'on_tick' );
    $chart-&gt;set_x_axis( position_axis =&gt; 'between' );
    </pre> </li> <li>&quot;reverse&quot; <p>Reverse the order of the axis categories or values. (Applicable to category and value axes.)</p>  <pre>    $chart-&gt;set_x_axis( reverse =&gt; 1 );
    </pre> </li> <li>&quot;log_base&quot; <p>Set the log base of the axis range. (Applicable to value axes only.)</p>  <pre>    $chart-&gt;set_x_axis( log_base =&gt; 10 );
    </pre> </li> <li>&quot;label_position&quot; <p>Set the &quot;Axis labels&quot; position for the axis. The following positions are available:</p>  <pre>    next_to (the default)
    high
    low
    none
    </pre> </li> <li>&quot;major_gridlines&quot; <p>Configure the major gridlines for the axis. The available properties are:</p>  <pre>    visible
    line
    </pre> <p>For example:</p>  <pre>    $chart-&gt;set_x_axis(
        major_gridlines =&gt; {
            visible =&gt; 1,
            line    =&gt; { color =&gt; 'red', width =&gt; 1.25, dash_type =&gt; 'dash' }
        }
    );
    </pre> <p>The &quot;visible&quot; property is usually on for the X-axis but it depends on the type of chart.</p> <p>The &quot;line&quot; property sets the gridline properties such as colour and width. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;minor_gridlines&quot; <p>This takes the same options as &quot;major_gridlines&quot; above.</p> <p>The minor gridline &quot;visible&quot; property is off by default for all chart types.</p> </li> <li>&quot;visible&quot; <p>Configure the visibility of the axis.</p>  <pre>    $chart-&gt;set_x_axis( visible =&gt; 0 );
    </pre> </li> <li>&quot;date_axis&quot; <p>This option is used to treat a category axis with date or time data as a Date Axis. (Applicable to category axes only.)</p>  <pre>    $chart-&gt;set_x_axis( date_axis =&gt; 1 );
    </pre> <p>This option also allows you to set &quot;max&quot; and &quot;min&quot; values for a category axis which isn't allowed by Excel for non-date category axes.</p> <p>See &quot;Date Category Axes&quot; for more details.</p> </li> <li>&quot;text_axis&quot; <p>This option is used to treat a category axis explicitly as a Text Axis. (Applicable to category axes only.)</p>  <pre>    $chart-&gt;set_x_axis( text_axis =&gt; 1 );
    </pre> </li> <li>&quot;minor_unit_type&quot; <p>For &quot;date_axis&quot; axes, see above, this option is used to set the type of the minor units. (Applicable to date category axes only.)</p>  <pre>    $chart-&gt;set_x_axis(
        date_axis         =&gt; 1,
        minor_unit        =&gt; 4,
        minor_unit_type   =&gt; 'months',
    );
    </pre> <p>The allowable values for this option are &quot;days&quot;, &quot;months&quot; and &quot;years&quot;.</p> </li> <li>&quot;major_unit_type&quot; <p>Same as &quot;minor_unit_type&quot;, see above, but for major axes unit types.</p> <p>More than one property can be set in a call to set_x_axis():</p>  <pre>    $chart-&gt;set_x_axis(
        name =&gt; 'Quarterly results',
        min  =&gt; 10,
        max  =&gt; 80,
    );
    </pre> </li> <li>&quot;major_tick_mark&quot; <p>Set the axis major tick mark type to one of the following values:</p>  <pre>    none
    inside
    outside
    cross   (inside and outside)
    </pre> <p>For example:</p>  <pre>    $chart-&gt;set_x_axis( major_tick_mark =&gt; 'none',
                        minor_tick_mark =&gt; 'inside' );
    </pre> </li> <li>&quot;minor_tick_mark&quot; <p>Set the axis minor tick mark type. Same as &quot;major_tick_mark&quot;, see above.</p> </li> <li>&quot;display_units&quot; <p>Set the display units for the axis. This can be useful if the axis numbers are very large but you don't want to represent them in scientific notation. (Applicable to value axes only.) The available display units are:</p>  <pre>    hundreds
    thousands
    ten_thousands
    hundred_thousands
    millions
    ten_millions
    hundred_millions
    billions
    trillions
    </pre> <p>Example:</p>  <pre>    $chart-&gt;set_x_axis( display_units =&gt; 'thousands' )
    $chart-&gt;set_y_axis( display_units =&gt; 'millions' )
    </pre> <p>* &quot;display_units_visible&quot;</p> <p>Control the visibility of the display units turned on by the previous option. This option is on by default. (Applicable to value axes only.)::</p>  <pre>    $chart-&gt;set_x_axis( display_units         =&gt; 'thousands',
                        display_units_visible =&gt; 0 )
    </pre> </li>
</ul> <h3><b>set_y_axis()</b></h3>
<p>The set_y_axis() method is used to set properties of the Y axis. The properties that can be set are the same as for &quot;set_x_axis&quot;, see above.</p> <h3><b>set_x2_axis()</b></h3>
<p>The set_x2_axis() method is used to set properties of the secondary X axis. The properties that can be set are the same as for &quot;set_x_axis&quot;, see above. The default properties for this axis are:</p>

<pre>    label_position =&gt; 'none',
    crossing       =&gt; 'max',
    visible        =&gt; 0,
</pre> <h3><b>set_y2_axis()</b></h3>
<p>The set_y2_axis() method is used to set properties of the secondary Y axis. The properties that can be set are the same as for &quot;set_x_axis&quot;, see above. The default properties for this axis are:</p>

<pre>    major_gridlines =&gt; { visible =&gt; 0 }
</pre> <h3><b>combine()</b></h3>
<p>The chart combine() method is used to combine two charts of different types, for example a column and line chart:</p>

<pre>    my $column_chart = $workbook-&gt;add_chart( type =&gt; 'column', embedded =&gt; 1 );
    # Configure the data series for the primary chart.
    $column_chart-&gt;add_series(...);
    # Create a new column chart. This will use this as the secondary chart.
    my $line_chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure the data series for the secondary chart.
    $line_chart-&gt;add_series(...);
    # Combine the charts.
    $column_chart-&gt;combine( $line_chart );
</pre>
<p>See &quot;Combined Charts&quot; for more details.</p> <h3><b>set_size()</b></h3>
<p>The set_size() method is used to set the dimensions of the chart. The size properties that can be set are:</p>

<pre>     width
     height
     x_scale
     y_scale
     x_offset
     y_offset
</pre>
<p>The &quot;width&quot; and &quot;height&quot; are in pixels. The default chart width is 480 pixels and the default height is 288 pixels. The size of the chart can be modified by setting the &quot;width&quot; and &quot;height&quot; or by setting the &quot;x_scale&quot; and &quot;y_scale&quot;:</p>

<pre>    $chart-&gt;set_size( width =&gt; 720, height =&gt; 576 );
    # Same as:
    $chart-&gt;set_size( x_scale =&gt; 1.5, y_scale =&gt; 2 );
</pre>
<p>The &quot;x_offset&quot; and &quot;y_offset&quot; position the top left corner of the chart in the cell that it is inserted into.</p>
<p>Note: the &quot;x_scale&quot;, &quot;y_scale&quot;, &quot;x_offset&quot; and &quot;y_offset&quot; parameters can also be set via the insert_chart() method:</p>

<pre>    $worksheet-&gt;insert_chart( 'E2', $chart, { x_offset =&gt;2,    y_offset =&gt; 4,
                                              x_scale  =&gt; 1.5, y_scale  =&gt; 2 } );
</pre> <h3><b>set_title()</b></h3>
<p>The set_title() method is used to set properties of the chart title.</p>

<pre>    $chart-&gt;set_title( name =&gt; 'Year End Results' );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;name&quot; <p>Set the name (title) for the chart. The name is displayed above the chart. The name can also be a formula such as &quot;=Sheet1!$A$1&quot;. The name property is optional. The default is to have no chart title.</p> </li> <li>&quot;font&quot; <p>Set the font properties for the chart title. See the &quot;CHART FONTS&quot; section below.</p> </li> <li>&quot;fill&quot; <p>Set the fill properties of the legend such as colour. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;pattern&quot; <p>Set the pattern fill properties of the legend. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;gradient&quot; <p>Set the gradient fill properties of the legend. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;overlay&quot; <p>Allow the title to be overlaid on the chart. Generally used with the layout property below.</p> </li> <li>&quot;layout&quot; <p>Set the &quot;(x, y)&quot; position of the title in chart relative units:</p>  <pre>    $chart-&gt;set_title(
        name    =&gt; 'Title',
        overlay =&gt; 1,
        layout  =&gt; {
            x =&gt; 0.42,
            y =&gt; 0.14,
        }
    );
    </pre> <p>See the &quot;CHART LAYOUT&quot; section below.</p> </li> <li>&quot;none&quot; <p>By default Excel adds an automatic chart title to charts with a single series and a user defined series name. The &quot;none&quot; option turns this default title off. It also turns off all other set_title() options.</p>  <pre>    $chart-&gt;set_title( none =&gt; 1 );
    </pre> </li>
</ul> <h3><b>set_legend()</b></h3>
<p>The set_legend() method is used to set properties of the chart legend.</p>
<p>The properties that can be set are:</p>
<ul> <li>&quot;none&quot; <p>The &quot;none&quot; option turns off the chart legend. In Excel chart legends are on by default:</p>  <pre>    $chart-&gt;set_legend( none =&gt; 1 );
    </pre> <p>Note, for backward compatibility, it is also possible to turn off the legend via the &quot;position&quot; property:</p>  <pre>    $chart-&gt;set_legend( position =&gt; 'none' );
    </pre> </li> <li>&quot;position&quot; <p>Set the position of the chart legend.</p>  <pre>    $chart-&gt;set_legend( position =&gt; 'bottom' );
    </pre> <p>The default legend position is &quot;right&quot;. The available positions are:</p>  <pre>    top
    bottom
    left
    right
    top_right
    overlay_left
    overlay_right
    overlay_top_right
    none
    </pre> </li> <li>&quot;border&quot; <p>Set the border properties of the legend such as colour and style. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;fill&quot; <p>Set the fill properties of the legend such as colour. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;pattern&quot; <p>Set the pattern fill properties of the legend. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;gradient&quot; <p>Set the gradient fill properties of the legend. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;font&quot; <p>Set the font properties of the chart legend:</p>  <pre>    $chart-&gt;set_legend( font =&gt; { bold =&gt; 1, italic =&gt; 1 } );
    </pre> <p>See the &quot;CHART FONTS&quot; section below.</p> </li> <li>&quot;delete_series&quot; <p>This allows you to remove 1 or more series from the legend (the series will still display on the chart). This property takes an array ref as an argument and the series are zero indexed:</p>  <pre>    # Delete/hide series index 0 and 2 from the legend.
    $chart-&gt;set_legend( delete_series =&gt; [0, 2] );
    </pre> </li> <li>&quot;layout&quot; <p>Set the &quot;(x, y)&quot; position of the legend in chart relative units:</p>  <pre>    $chart-&gt;set_legend(
        layout =&gt; {
            x      =&gt; 0.80,
            y      =&gt; 0.37,
            width  =&gt; 0.12,
            height =&gt; 0.25,
        }
    );
    </pre> <p>See the &quot;CHART LAYOUT&quot; section below.</p> </li>
</ul> <h3><b>set_chartarea()</b></h3>
<p>The set_chartarea() method is used to set the properties of the chart area.</p>

<pre>    $chart-&gt;set_chartarea(
        border =&gt; { none  =&gt; 1 },
        fill   =&gt; { color =&gt; 'red' }
    );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;border&quot; <p>Set the border properties of the chartarea such as colour and style. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;fill&quot; <p>Set the fill properties of the chartarea such as colour. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;pattern&quot; <p>Set the pattern fill properties of the chartarea. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;gradient&quot; <p>Set the gradient fill properties of the chartarea. See the &quot;CHART FORMATTING&quot; section below.</p> </li>
</ul> <h3><b>set_plotarea()</b></h3>
<p>The set_plotarea() method is used to set properties of the plot area of a chart.</p>

<pre>    $chart-&gt;set_plotarea(
        border =&gt; { color =&gt; 'yellow', width =&gt; 1, dash_type =&gt; 'dash' },
        fill   =&gt; { color =&gt; '#92D050' }
    );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;border&quot; <p>Set the border properties of the plotarea such as colour and style. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;fill&quot; <p>Set the fill properties of the plotarea such as colour. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;pattern&quot; <p>Set the pattern fill properties of the plotarea. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;gradient&quot; <p>Set the gradient fill properties of the plotarea. See the &quot;CHART FORMATTING&quot; section below.</p> </li> <li>&quot;layout&quot; <p>Set the &quot;(x, y)&quot; position of the plotarea in chart relative units:</p>  <pre>    $chart-&gt;set_plotarea(
        layout =&gt; {
            x      =&gt; 0.35,
            y      =&gt; 0.26,
            width  =&gt; 0.62,
            height =&gt; 0.50,
        }
    );
    </pre> <p>See the &quot;CHART LAYOUT&quot; section below.</p> </li>
</ul> <h3><b>set_style()</b></h3>
<p>The set_style() method is used to set the style of the chart to one of the 42 built-in styles available on the 'Design' tab in Excel:</p>

<pre>    $chart-&gt;set_style( 4 );
</pre>
<p>The default style is 2.</p> <h3><b>set_table()</b></h3>
<p>The set_table() method adds a data table below the horizontal axis with the data used to plot the chart.</p>

<pre>    $chart-&gt;set_table();
</pre>
<p>The available options, with default values are:</p>

<pre>    vertical   =&gt; 1    # Display vertical lines in the table.
    horizontal =&gt; 1    # Display horizontal lines in the table.
    outline    =&gt; 1    # Display an outline in the table.
    show_keys  =&gt; 0    # Show the legend keys with the table data.
    font       =&gt; {}   # Standard chart font properties.
</pre>
<p>The data table can only be shown with Bar, Column, Line, Area and stock charts. For font properties see the &quot;CHART FONTS&quot; section below.</p> <h3>set_up_down_bars</h3>
<p>The set_up_down_bars() method adds Up-Down bars to Line charts to indicate the difference between the first and last data series.</p>

<pre>    $chart-&gt;set_up_down_bars();
</pre>
<p>It is possible to format the up and down bars to add &quot;fill&quot;, &quot;pattern&quot;, &quot;gradient&quot; and &quot;border&quot; properties if required. See the &quot;CHART FORMATTING&quot; section below.</p>

<pre>    $chart-&gt;set_up_down_bars(
        up   =&gt; { fill =&gt; { color =&gt; 'green' } },
        down =&gt; { fill =&gt; { color =&gt; 'red' } },
    );
</pre>
<p>Up-down bars can only be applied to Line charts and to Stock charts (by default).</p> <h3>set_drop_lines</h3>
<p>The set_drop_lines() method adds Drop Lines to charts to show the Category value of points in the data.</p>

<pre>    $chart-&gt;set_drop_lines();
</pre>
<p>It is possible to format the Drop Line &quot;line&quot; properties if required. See the &quot;CHART FORMATTING&quot; section below.</p>

<pre>    $chart-&gt;set_drop_lines( line =&gt; { color =&gt; 'red', dash_type =&gt; 'square_dot' } );
</pre>
<p>Drop Lines are only available in Line, Area and Stock charts.</p> <h3>set_high_low_lines</h3>
<p>The set_high_low_lines() method adds High-Low lines to charts to show the maximum and minimum values of points in a Category.</p>

<pre>    $chart-&gt;set_high_low_lines();
</pre>
<p>It is possible to format the High-Low Line &quot;line&quot; properties if required. See the &quot;CHART FORMATTING&quot; section below.</p>

<pre>    $chart-&gt;set_high_low_lines( line =&gt; { color =&gt; 'red' } );
</pre>
<p>High-Low Lines are only available in Line and Stock charts.</p> <h3><b>show_blanks_as()</b></h3>
<p>The show_blanks_as() method controls how blank data is displayed in a chart.</p>

<pre>    $chart-&gt;show_blanks_as( 'span' );
</pre>
<p>The available options are:</p>

<pre>        gap    # Blank data is shown as a gap. The default.
        zero   # Blank data is displayed as zero.
        span   # Blank data is connected with a line.
</pre> <h3><b>show_na_as_empty_cell()</b></h3>
<p>The show_na_as_empty_cell() method enables the option to display &quot;#N/A&quot; as a blank cell in a chart.</p> <h3><b>show_hidden_data()</b></h3>
<p>Display data in hidden rows or columns on the chart.</p>

<pre>    $chart-&gt;show_hidden_data();
</pre> <h2>SERIES OPTIONS</h2>
<p>This section details the following properties of add_series() in more detail:</p>

<pre>    marker
    trendline
    y_error_bars
    x_error_bars
    data_labels
    points
    smooth
</pre> <h3>Marker</h3>
<p>The marker format specifies the properties of the markers used to distinguish series on a chart. In general only Line and Scatter chart types and trendlines use markers.</p>
<p>The following properties can be set for &quot;marker&quot; formats in a chart.</p>

<pre>    type
    size
    border
    fill
    pattern
    gradient
</pre>
<p>The &quot;type&quot; property sets the type of marker that is used with a series.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        marker     =&gt; { type =&gt; 'diamond' },
    );
</pre>
<p>The following &quot;type&quot; properties can be set for &quot;marker&quot; formats in a chart. These are shown in the same order as in the Excel format dialog.</p>

<pre>    automatic
    none
    square
    diamond
    triangle
    x
    star
    short_dash
    long_dash
    circle
    plus
</pre>
<p>The &quot;automatic&quot; type is a special case which turns on a marker using the default marker style for the particular series number.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        marker     =&gt; { type =&gt; 'automatic' },
    );
</pre>
<p>If &quot;automatic&quot; is on then other marker properties such as size, border or fill cannot be set.</p>
<p>The &quot;size&quot; property sets the size of the marker and is generally used in conjunction with &quot;type&quot;.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        marker     =&gt; { type =&gt; 'diamond', size =&gt; 7 },
    );
</pre>
<p>Nested &quot;border&quot; and &quot;fill&quot; properties can also be set for a marker. See the &quot;CHART FORMATTING&quot; section below.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        marker     =&gt; {
            type    =&gt; 'square',
            size    =&gt; 5,
            border  =&gt; { color =&gt; 'red' },
            fill    =&gt; { color =&gt; 'yellow' },
        },
    );
</pre> <h3>Trendline</h3>
<p>A trendline can be added to a chart series to indicate trends in the data such as a moving average or a polynomial fit.</p>
<p>The following properties can be set for trendlines in a chart series.</p>

<pre>    type
    order               (for polynomial trends)
    period              (for moving average)
    forward             (for all except moving average)
    backward            (for all except moving average)
    name
    line
    intercept           (for exponential, linear and polynomial only)
    display_equation    (for all except moving average)
    display_r_squared   (for all except moving average)
</pre>
<p>The &quot;type&quot; property sets the type of trendline in the series.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        trendline  =&gt; { type =&gt; 'linear' },
    );
</pre>
<p>The available &quot;trendline&quot; types are:</p>

<pre>    exponential
    linear
    log
    moving_average
    polynomial
    power
</pre>
<p>A &quot;polynomial&quot; trendline can also specify the &quot;order&quot; of the polynomial. The default value is 2.</p>

<pre>    $chart-&gt;add_series(
        values    =&gt; '=Sheet1!$B$1:$B$5',
        trendline =&gt; {
            type  =&gt; 'polynomial',
            order =&gt; 3,
        },
    );
</pre>
<p>A &quot;moving_average&quot; trendline can also specify the &quot;period&quot; of the moving average. The default value is 2.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        trendline  =&gt; {
            type   =&gt; 'moving_average',
            period =&gt; 3,
        },
    );
</pre>
<p>The &quot;forward&quot; and &quot;backward&quot; properties set the forecast period of the trendline.</p>

<pre>    $chart-&gt;add_series(
        values    =&gt; '=Sheet1!$B$1:$B$5',
        trendline =&gt; {
            type     =&gt; 'linear',
            forward  =&gt; 0.5,
            backward =&gt; 0.5,
        },
    );
</pre>
<p>The &quot;name&quot; property sets an optional name for the trendline that will appear in the chart legend. If it isn't specified the Excel default name will be displayed. This is usually a combination of the trendline type and the series name.</p>

<pre>    $chart-&gt;add_series(
        values    =&gt; '=Sheet1!$B$1:$B$5',
        trendline =&gt; {
            type =&gt; 'linear',
            name =&gt; 'Interpolated trend',
        },
    );
</pre>
<p>The &quot;intercept&quot; property sets the point where the trendline crosses the Y (value) axis:</p>

<pre>    $chart-&gt;add_series(
        values    =&gt; '=Sheet1!$B$1:$B$5',
        trendline =&gt; {
            type      =&gt; 'linear',
            intercept =&gt; 0.8,
        },
    );
</pre>
<p>The &quot;display_equation&quot; property displays the trendline equation on the chart.</p>

<pre>    $chart-&gt;add_series(
        values    =&gt; '=Sheet1!$B$1:$B$5',
        trendline =&gt; {
            type             =&gt; 'linear',
            display_equation =&gt; 1,
        },
    );
</pre>
<p>The &quot;display_r_squared&quot; property displays the R squared value of the trendline on the chart.</p>

<pre>    $chart-&gt;add_series(
        values    =&gt; '=Sheet1!$B$1:$B$5',
        trendline =&gt; {
            type              =&gt; 'linear',
            display_r_squared =&gt; 1
        },
    );
</pre>
<p>Several of these properties can be set in one go:</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        trendline  =&gt; {
            type              =&gt; 'polynomial',
            name              =&gt; 'My trend name',
            order             =&gt; 2,
            forward           =&gt; 0.5,
            backward          =&gt; 0.5,
            intercept         =&gt; 1.5,
            display_equation  =&gt; 1,
            display_r_squared =&gt; 1,
            line              =&gt; {
                color     =&gt; 'red',
                width     =&gt; 1,
                dash_type =&gt; 'long_dash',
            }
        },
    );
</pre>
<p>Trendlines cannot be added to series in a stacked chart or pie chart, radar chart, doughnut or (when implemented) to 3D, or surface charts.</p> <h3>Error Bars</h3>
<p>Error bars can be added to a chart series to indicate error bounds in the data. The error bars can be vertical &quot;y_error_bars&quot; (the most common type) or horizontal &quot;x_error_bars&quot; (for Bar and Scatter charts only).</p>
<p>The following properties can be set for error bars in a chart series.</p>

<pre>    type
    value        (for all types except standard error and custom)
    plus_values  (for custom only)
    minus_values (for custom only)
    direction
    end_style
    line
</pre>
<p>The &quot;type&quot; property sets the type of error bars in the series.</p>

<pre>    $chart-&gt;add_series(
        values       =&gt; '=Sheet1!$B$1:$B$5',
        y_error_bars =&gt; { type =&gt; 'standard_error' },
    );
</pre>
<p>The available error bars types are available:</p>

<pre>    fixed
    percentage
    standard_deviation
    standard_error
    custom
</pre>
<p>All error bar types, except for &quot;standard_error&quot; and &quot;custom&quot; must also have a value associated with it for the error bounds:</p>

<pre>    $chart-&gt;add_series(
        values       =&gt; '=Sheet1!$B$1:$B$5',
        y_error_bars =&gt; {
            type  =&gt; 'percentage',
            value =&gt; 5,
        },
    );
</pre>
<p>The &quot;custom&quot; error bar type must specify &quot;plus_values&quot; and &quot;minus_values&quot; which should either by a &quot;Sheet1!$A$1:$A$5&quot; type range formula or an arrayref of values:</p>

<pre>    $chart-&gt;add_series(
        categories   =&gt; '=Sheet1!$A$1:$A$5',
        values       =&gt; '=Sheet1!$B$1:$B$5',
        y_error_bars =&gt; {
            type         =&gt; 'custom',
            plus_values  =&gt; '=Sheet1!$C$1:$C$5',
            minus_values =&gt; '=Sheet1!$D$1:$D$5',
        },
    );
    # or
    $chart-&gt;add_series(
        categories   =&gt; '=Sheet1!$A$1:$A$5',
        values       =&gt; '=Sheet1!$B$1:$B$5',
        y_error_bars =&gt; {
            type         =&gt; 'custom',
            plus_values  =&gt; [1, 1, 1, 1, 1],
            minus_values =&gt; [2, 2, 2, 2, 2],
        },
    );
</pre>
<p>Note, as in Excel the items in the &quot;minus_values&quot; do not need to be negative.</p>
<p>The &quot;direction&quot; property sets the direction of the error bars. It should be one of the following:</p>

<pre>    plus    # Positive direction only.
    minus   # Negative direction only.
    both    # Plus and minus directions, The default.
</pre>
<p>The &quot;end_style&quot; property sets the style of the error bar end cap. The options are 1 (the default) or 0 (for no end cap):</p>

<pre>    $chart-&gt;add_series(
        values       =&gt; '=Sheet1!$B$1:$B$5',
        y_error_bars =&gt; {
            type      =&gt; 'fixed',
            value     =&gt; 2,
            end_style =&gt; 0,
            direction =&gt; 'minus'
        },
    );
</pre> <h3>Data Labels</h3>
<p>Data labels can be added to a chart series to indicate the values of the plotted data points.</p>
<p>The following properties can be set for &quot;data_labels&quot; formats in a chart.</p>

<pre>    value
    category
    series_name
    position
    percentage
    leader_lines
    separator
    legend_key
    num_format
    font
    border
    fill
    pattern
    gradient
    custom
</pre>
<p>The &quot;value&quot; property turns on the <i>Value</i> data label for a series.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { value =&gt; 1 },
    );
</pre>
<p>The &quot;category&quot; property turns on the <i>Category Name</i> data label for a series.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { category =&gt; 1 },
    );
</pre>
<p>The &quot;series_name&quot; property turns on the <i>Series Name</i> data label for a series.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { series_name =&gt; 1 },
    );
</pre>
<p>The &quot;position&quot; property is used to position the data label for a series.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { value =&gt; 1, position =&gt; 'center' },
    );
</pre>
<p>In Excel the data label positions vary for different chart types. The allowable positions are:</p>

<pre>    |  Position     |  Line     |  Bar      |  Pie      |  Area     |
    |               |  Scatter  |  Column   |  Doughnut |  Radar    |
    |               |  Stock    |           |           |           |
    |---------------|-----------|-----------|-----------|-----------|
    |  center       |  Yes      |  Yes      |  Yes      |  Yes*     |
    |  right        |  Yes*     |           |           |           |
    |  left         |  Yes      |           |           |           |
    |  above        |  Yes      |           |           |           |
    |  below        |  Yes      |           |           |           |
    |  inside_base  |           |  Yes      |           |           |
    |  inside_end   |           |  Yes      |  Yes      |           |
    |  outside_end  |           |  Yes*     |  Yes      |           |
    |  best_fit     |           |           |  Yes*     |           |
</pre>
<p>Note: The * indicates the default position for each chart type in Excel, if a position isn't specified.</p>
<p>The &quot;percentage&quot; property is used to turn on the display of data labels as a <i>Percentage</i> for a series. It is mainly used for pie and doughnut charts.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { percentage =&gt; 1 },
    );
</pre>
<p>The &quot;leader_lines&quot; property is used to turn on <i>Leader Lines</i> for the data label for a series. It is mainly used for pie charts.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { value =&gt; 1, leader_lines =&gt; 1 },
    );
</pre>
<p>Note: Even when leader lines are turned on they aren't automatically visible in Excel or Excel::Writer::XLSX. Due to an Excel limitation (or design) leader lines only appear if the data label is moved manually or if the data labels are very close and need to be adjusted automatically.</p>
<p>The &quot;separator&quot; property is used to change the separator between multiple data label items:</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { percentage =&gt; 1 },
        data_labels =&gt; { value =&gt; 1, category =&gt; 1, separator =&gt; &quot;\n&quot; },
    );
</pre>
<p>The separator value must be one of the following strings:</p>

<pre>            ','
            ';'
            '.'
            &quot;\n&quot;
            ' '
</pre>
<p>The &quot;legend_key&quot; property is used to turn on <i>Legend Key</i> for the data label for a series:</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$B$1:$B$5',
        data_labels =&gt; { value =&gt; 1, legend_key =&gt; 1 },
    );
</pre>
<p>The &quot;num_format&quot; property is used to set the number format for the data labels.</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$A$1:$A$5',
        data_labels =&gt; { value =&gt; 1, num_format =&gt; '#,##0.00' },
    );
</pre>
<p>The number format is similar to the Worksheet Cell Format &quot;num_format&quot; apart from the fact that a format index cannot be used. The explicit format string must be used as shown above. See &quot;<b>set_num_format()</b>&quot; in Excel::Writer::XLSX for more information.</p>
<p>The &quot;font&quot; property is used to set the font properties of the data labels in a series:</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$A$1:$A$5',
        data_labels =&gt; {
            value =&gt; 1,
            font  =&gt; { name =&gt; 'Consolas' }
        },
    );
</pre>
<p>The &quot;font&quot; property is also used to rotate the data labels in a series:</p>

<pre>    $chart-&gt;add_series(
        values      =&gt; '=Sheet1!$A$1:$A$5',
        data_labels =&gt; {
            value =&gt; 1,
            font  =&gt; { rotation =&gt; 45 }
        },
    );
</pre>
<p>See the &quot;CHART FONTS&quot; section below.</p>
<p>The &quot;border&quot; property sets the border properties of the data labels such as colour and style. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>The &quot;fill&quot; property sets the fill properties of the data labels such as colour. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>Example of setting data label formatting:</p>

<pre>    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
        data_labels =&gt; { value  =&gt; 1,
                         border =&gt; {color =&gt; 'red'},
                         fill   =&gt; {color =&gt; 'yellow'} },
    );
</pre>
<p>The &quot;pattern&quot; property sets the pattern properties of the data labels. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>The &quot;gradient&quot; property sets the gradient properties of the data labels. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>The &quot;custom&quot; property is used to set the properties of individual data labels, see below.</p> <h3>Custom Data Labels</h3>
<p>The &quot;custom&quot; property data label property is used to set the properties of individual data labels in a series. The most common use for this is to set custom text or number labels:</p>

<pre>    my $custom_labels = [
        { value =&gt; 'Jan' },
        { value =&gt; 'Feb' },
        { value =&gt; 'Mar' },
        { value =&gt; 'Apr' },
        { value =&gt; 'May' },
        { value =&gt; 'Jun' },
    ];
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
        data_labels =&gt; { value =&gt; 1, custom =&gt; $custom_labels },
    );
</pre>
<p>As shown in the previous examples th &quot;custom&quot; property should be a list of dicts. Any property dict that is set to &quot;undef&quot; or not included in the list will be assigned the default data label value:</p>

<pre>    my $custom_labels = [
        undef,
        { value =&gt; 'Feb' },
        { value =&gt; 'Mar' },
        { value =&gt; 'Apr' },
    ];
</pre>
<p>The property elements of the &quot;custom&quot; lists should be dicts with the following allowable keys/sub-properties:</p>

<pre>    value
    font
    border
    fill
    pattern
    gradient
    delete
    position
</pre>
<p>The &quot;value&quot; property should be a string, number or formula string that refers to a cell from which the value will be taken:</p>

<pre>    $custom_labels = [
        { value =&gt; '=Sheet1!$C$2' },
        { value =&gt; '=Sheet1!$C$3' },
        { value =&gt; '=Sheet1!$C$4' },
        { value =&gt; '=Sheet1!$C$5' },
        { value =&gt; '=Sheet1!$C$6' },
        { value =&gt; '=Sheet1!$C$7' },
    ];
</pre>
<p>The &quot;font&quot; property is used to set the font of the custom data label of a series (See the &quot;CHART FONTS&quot; section below):</p>

<pre>    $custom_labels = [
        { value =&gt; '=Sheet1!$C$1', font =&gt; { color =&gt; 'red' } },
        { value =&gt; '=Sheet1!$C$2', font =&gt; { color =&gt; 'red' } },
        { value =&gt; '=Sheet1!$C$2', font =&gt; { color =&gt; 'red' } },
        { value =&gt; '=Sheet1!$C$4', font =&gt; { color =&gt; 'red' } },
        { value =&gt; '=Sheet1!$C$5', font =&gt; { color =&gt; 'red' } },
        { value =&gt; '=Sheet1!$C$6', font =&gt; { color =&gt; 'red' } },
    ];
</pre>
<p>The &quot;border&quot; property sets the border properties of the data labels such as colour and style. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>The &quot;fill&quot; property sets the fill properties of the data labels such as colour. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>Example of setting custom data label formatting:</p>

<pre>    $custom_labels = [
        { value =&gt; 'Jan', border =&gt; {color =&gt; 'blue'} },
        { value =&gt; 'Feb' },
        { value =&gt; 'Mar' },
        { value =&gt; 'Apr' },
        { value =&gt; 'May' },
        { value =&gt; 'Jun', fill   =&gt; {color =&gt; 'green'} },
    ];
</pre>
<p>The &quot;pattern&quot; property sets the pattern properties of the data labels. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>The &quot;gradient&quot; property sets the gradient properties of the data labels. See the &quot;CHART FORMATTING&quot; section below.</p>
<p>The &quot;delete&quot; property can be used to delete labels in a series. This can be useful if you want to highlight one or more cells in the series, for example the maximum and the minimum:</p>

<pre>    $custom_labels = [
        undef,
        { delete =&gt; 1 },
        { delete =&gt; 1 },
        { delete =&gt; 1 },
        { delete =&gt; 1 },
        undef,
    ];
</pre>
<p>The &quot;position&quot; property is used to position the custom data such as &quot;center&quot; or &quot;left&quot; relative to the data point. See the explanation for the &quot;position&quot; property of series data labels above.</p> <h3>Points</h3>
<p>In general formatting is applied to an entire series in a chart. However, it is occasionally required to format individual points in a series. In particular this is required for Pie and Doughnut charts where each segment is represented by a point.</p>
<p>In these cases it is possible to use the &quot;points&quot; property of add_series():</p>

<pre>    $chart-&gt;add_series(
        values =&gt; '=Sheet1!$A$1:$A$3',
        points =&gt; [
            { fill =&gt; { color =&gt; '#FF0000' } },
            { fill =&gt; { color =&gt; '#CC0000' } },
            { fill =&gt; { color =&gt; '#990000' } },
        ],
    );
</pre>
<p>The &quot;points&quot; property takes an array ref of format options (see the &quot;CHART FORMATTING&quot; section below). To assign default properties to points in a series pass &quot;undef&quot; values in the array ref:</p>

<pre>    # Format point 3 of 3 only.
    $chart-&gt;add_series(
        values =&gt; '=Sheet1!$A$1:$A$3',
        points =&gt; [
            undef,
            undef,
            { fill =&gt; { color =&gt; '#990000' } },
        ],
    );
    # Format the first point only.
    $chart-&gt;add_series(
        values =&gt; '=Sheet1!$A$1:$A$3',
        points =&gt; [ { fill =&gt; { color =&gt; '#FF0000' } } ],
    );
</pre> <h3>Smooth</h3>
<p>The &quot;smooth&quot; option is used to set the smooth property of a line series. It is only applicable to the &quot;Line&quot; and &quot;Scatter&quot; chart types.</p>

<pre>    $chart-&gt;add_series( values =&gt; '=Sheet1!$C$1:$C$5',
                        smooth =&gt; 1 );
</pre> <h2>CHART FORMATTING</h2>
<p>The following chart formatting properties can be set for any chart object that they apply to (and that are supported by Excel::Writer::XLSX) such as chart lines, column fill areas, plot area borders, markers, gridlines and other chart elements documented above.</p>

<pre>    line
    border
    fill
    pattern
    gradient
</pre>
<p>Chart formatting properties are generally set using hash refs.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { color =&gt; 'blue' },
    );
</pre>
<p>In some cases the format properties can be nested. For example a &quot;marker&quot; may contain &quot;border&quot; and &quot;fill&quot; sub-properties.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { color =&gt; 'blue' },
        marker     =&gt; {
            type    =&gt; 'square',
            size    =&gt; 5,
            border  =&gt; { color =&gt; 'red' },
            fill    =&gt; { color =&gt; 'yellow' },
        },
    );
</pre> <h3>Line</h3>
<p>The line format is used to specify properties of line objects that appear in a chart such as a plotted line on a chart or a border.</p>
<p>The following properties can be set for &quot;line&quot; formats in a chart.</p>

<pre>    none
    color
    width
    dash_type
    transparency
</pre>
<p>The &quot;none&quot; property is used to turn the &quot;line&quot; off (it is always on by default except in Scatter charts). This is useful if you wish to plot a series with markers but without a line.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { none =&gt; 1 },
    );
</pre>
<p>The &quot;color&quot; property sets the color of the &quot;line&quot;.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { color =&gt; 'red' },
    );
</pre>
<p>The available colours are shown in the main Excel::Writer::XLSX documentation. It is also possible to set the colour of a line with a HTML style RGB colour:</p>

<pre>    $chart-&gt;add_series(
        line       =&gt; { color =&gt; '#FF0000' },
    );
</pre>
<p>The &quot;width&quot; property sets the width of the &quot;line&quot;. It should be specified in increments of 0.25 of a point as in Excel.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { width =&gt; 3.25 },
    );
</pre>
<p>The &quot;dash_type&quot; property sets the dash style of the line.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { dash_type =&gt; 'dash_dot' },
    );
</pre>
<p>The following &quot;dash_type&quot; values are available. They are shown in the order that they appear in the Excel dialog.</p>

<pre>    solid
    round_dot
    square_dot
    dash
    dash_dot
    long_dash
    long_dash_dot
    long_dash_dot_dot
</pre>
<p>The default line style is &quot;solid&quot;.</p>
<p>The &quot;transparency&quot; property sets the transparency of the &quot;line&quot; color in the integer range 1 - 100. The color must be set for transparency to work, it doesn't work with an automatic/default color:</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; { color =&gt; 'yellow', transparency =&gt; 50 },
    );
</pre>
<p>More than one &quot;line&quot; property can be specified at a time:</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        line       =&gt; {
            color     =&gt; 'red',
            width     =&gt; 1.25,
            dash_type =&gt; 'square_dot',
        },
    );
</pre> <h3>Border</h3>
<p>The &quot;border&quot; property is a synonym for &quot;line&quot;.</p>
<p>It can be used as a descriptive substitute for &quot;line&quot; in chart types such as Bar and Column that have a border and fill style rather than a line style. In general chart objects with a &quot;border&quot; property will also have a fill property.</p> <h3>Solid Fill</h3>
<p>The fill format is used to specify filled areas of chart objects such as the interior of a column or the background of the chart itself.</p>
<p>The following properties can be set for &quot;fill&quot; formats in a chart.</p>

<pre>    none
    color
    transparency
</pre>
<p>The &quot;none&quot; property is used to turn the &quot;fill&quot; property off (it is generally on by default).</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        fill       =&gt; { none =&gt; 1 },
    );
</pre>
<p>The &quot;color&quot; property sets the colour of the &quot;fill&quot; area.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        fill       =&gt; { color =&gt; 'red' },
    );
</pre>
<p>The available colours are shown in the main Excel::Writer::XLSX documentation. It is also possible to set the colour of a fill with a HTML style RGB colour:</p>

<pre>    $chart-&gt;add_series(
        fill       =&gt; { color =&gt; '#FF0000' },
    );
</pre>
<p>The &quot;transparency&quot; property sets the transparency of the solid fill color in the integer range 1 - 100. The color must be set for transparency to work, it doesn't work with an automatic/default color:</p>

<pre>    $chart-&gt;set_chartarea( fill =&gt; { color =&gt; 'yellow', transparency =&gt; 75 } );
</pre>
<p>The &quot;fill&quot; format is generally used in conjunction with a &quot;border&quot; format which has the same properties as a &quot;line&quot; format.</p>

<pre>    $chart-&gt;add_series(
        values     =&gt; '=Sheet1!$B$1:$B$5',
        border     =&gt; { color =&gt; 'red' },
        fill       =&gt; { color =&gt; 'yellow' },
    );
</pre> <h3>Pattern Fill</h3>
<p>The pattern fill format is used to specify pattern filled areas of chart objects such as the interior of a column or the background of the chart itself.</p>
<p>The following properties can be set for &quot;pattern&quot; fill formats in a chart:</p>

<pre>    pattern:   the pattern to be applied (required)
    fg_color:  the foreground color of the pattern (required)
    bg_color:  the background color (optional, defaults to white)
</pre>
<p>For example:</p>

<pre>    $chart-&gt;set_plotarea(
        pattern =&gt; {
            pattern  =&gt; 'percent_5',
            fg_color =&gt; 'red',
            bg_color =&gt; 'yellow',
        }
    );
</pre>
<p>The following patterns can be applied:</p>

<pre>    percent_5
    percent_10
    percent_20
    percent_25
    percent_30
    percent_40
    percent_50
    percent_60
    percent_70
    percent_75
    percent_80
    percent_90
    light_downward_diagonal
    light_upward_diagonal
    dark_downward_diagonal
    dark_upward_diagonal
    wide_downward_diagonal
    wide_upward_diagonal
    light_vertical
    light_horizontal
    narrow_vertical
    narrow_horizontal
    dark_vertical
    dark_horizontal
    dashed_downward_diagonal
    dashed_upward_diagonal
    dashed_horizontal
    dashed_vertical
    small_confetti
    large_confetti
    zigzag
    wave
    diagonal_brick
    horizontal_brick
    weave
    plaid
    divot
    dotted_grid
    dotted_diamond
    shingle
    trellis
    sphere
    small_grid
    large_grid
    small_check
    large_check
    outlined_diamond
    solid_diamond
</pre>
<p>The foreground color, &quot;fg_color&quot;, is a required parameter and can be a Html style &quot;#RRGGBB&quot; string or a limited number of named colors. The available colours are shown in the main Excel::Writer::XLSX documentation.</p>
<p>The background color, &quot;bg_color&quot;, is optional and defaults to black.</p>
<p>If a pattern fill is used on a chart object it overrides the solid fill properties of the object.</p> <h3>Gradient Fill</h3>
<p>The gradient fill format is used to specify gradient filled areas of chart objects such as the interior of a column or the background of the chart itself.</p>
<p>The following properties can be set for &quot;gradient&quot; fill formats in a chart:</p>

<pre>    colors:    a list of colors
    positions: an optional list of positions for the colors
    type:      the optional type of gradient fill
    angle:     the optional angle of the linear fill
</pre>
<p>The &quot;colors&quot; property sets a list of colors that define the &quot;gradient&quot;:</p>

<pre>    $chart-&gt;set_plotarea(
        gradient =&gt; { colors =&gt; [ '#DDEBCF', '#9CB86E', '#156B13' ] }
    );
</pre>
<p>Excel allows between 2 and 10 colors in a gradient but it is unlikely that you will require more than 2 or 3.</p>
<p>As with solid or pattern fill it is also possible to set the colors of a gradient with a Html style &quot;#RRGGBB&quot; string or a limited number of named colors. The available colours are shown in the main Excel::Writer::XLSX documentation:</p>

<pre>    $chart-&gt;add_series(
        values   =&gt; '=Sheet1!$A$1:$A$5',
        gradient =&gt; { colors =&gt; [ 'red', 'green' ] }
    );
</pre>
<p>The &quot;positions&quot; defines an optional list of positions, between 0 and 100, of where the colors in the gradient are located. Default values are provided for &quot;colors&quot; lists of between 2 and 4 but they can be specified if required:</p>

<pre>    $chart-&gt;add_series(
        values   =&gt; '=Sheet1!$A$1:$A$5',
        gradient =&gt; {
            colors    =&gt; [ '#DDEBCF', '#156B13' ],
            positions =&gt; [ 10,        90 ],
        }
    );
</pre>
<p>The &quot;type&quot; property can have one of the following values:</p>

<pre>    linear        (the default)
    radial
    rectangular
    path
</pre>
<p>For example:</p>

<pre>    $chart-&gt;add_series(
        values   =&gt; '=Sheet1!$A$1:$A$5',
        gradient =&gt; {
            colors =&gt; [ '#DDEBCF', '#9CB86E', '#156B13' ],
            type   =&gt; 'radial'
        }
    );
</pre>
<p>If &quot;type&quot; isn't specified it defaults to &quot;linear&quot;.</p>
<p>For a &quot;linear&quot; fill the angle of the gradient can also be specified:</p>

<pre>    $chart-&gt;add_series(
        values   =&gt; '=Sheet1!$A$1:$A$5',
        gradient =&gt; { colors =&gt; [ '#DDEBCF', '#9CB86E', '#156B13' ],
                      angle =&gt; 30 }
    );
</pre>
<p>The default angle is 90 degrees.</p>
<p>If gradient fill is used on a chart object it overrides the solid fill and pattern fill properties of the object.</p> <h2>CHART FONTS</h2>
<p>The following font properties can be set for any chart object that they apply to (and that are supported by Excel::Writer::XLSX) such as chart titles, axis labels, axis numbering and data labels. They correspond to the equivalent Worksheet cell Format object properties. See &quot;FORMAT_METHODS&quot; in Excel::Writer::XLSX for more information.</p>

<pre>    name
    size
    bold
    italic
    underline
    rotation
    color
</pre>
<p>The following explains the available font properties:</p>
<ul> <li>&quot;name&quot; <p>Set the font name:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { name =&gt; 'Arial' } );
    </pre> </li> <li>&quot;size&quot; <p>Set the font size:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { name =&gt; 'Arial', size =&gt; 10 } );
    </pre> </li> <li>&quot;bold&quot; <p>Set the font bold property, should be 0 or 1:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { bold =&gt; 1 } );
    </pre> </li> <li>&quot;italic&quot; <p>Set the font italic property, should be 0 or 1:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { italic =&gt; 1 } );
    </pre> </li> <li>&quot;underline&quot; <p>Set the font underline property, should be 0 or 1:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { underline =&gt; 1 } );
    </pre> </li> <li>&quot;rotation&quot; <p>Set the font rotation in the integer range -90 to 90, and 270-271:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { rotation =&gt; 45 } );
    </pre> <p>This is useful for displaying large axis data such as dates in a more compact format.</p> <p>There are 2 special case angles outside the range -90 to 90:</p> </li>
</ul> <ul> <li>270: Stacked text, where the text runs from top to bottom.</li> <li>271: A special variant of stacked text for East Asian fonts.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;color&quot; <p>Set the font color property. Can be a color index, a color name or HTML style RGB colour:</p>  <pre>    $chart-&gt;set_x_axis( num_font =&gt; { color =&gt; 'red' } );
    $chart-&gt;set_y_axis( num_font =&gt; { color =&gt; '#92D050' } );
    </pre> </dd>
</dl>
<p>Here is an example of Font formatting in a Chart program:</p>

<pre>    # Format the chart title.
    $chart-&gt;set_title(
        name      =&gt; 'Sales Results Chart',
        name_font =&gt; {
            name  =&gt; 'Calibri',
            color =&gt; 'yellow',
        },
    );
    # Format the X-axis.
    $chart-&gt;set_x_axis(
        name      =&gt; 'Month',
        name_font =&gt; {
            name  =&gt; 'Arial',
            color =&gt; '#92D050'
        },
        num_font =&gt; {
            name  =&gt; 'Courier New',
            color =&gt; '#00B0F0',
        },
    );
    # Format the Y-axis.
    $chart-&gt;set_y_axis(
        name      =&gt; 'Sales (1000 units)',
        name_font =&gt; {
            name      =&gt; 'Century',
            underline =&gt; 1,
            color     =&gt; 'red'
        },
        num_font =&gt; {
            bold   =&gt; 1,
            italic =&gt; 1,
            color  =&gt; '#7030A0',
        },
    );
</pre> <h2>CHART LAYOUT</h2>
<p>The position of the chart in the worksheet is controlled by the set_size() method shown above.</p>
<p>It is also possible to change the layout of the following chart sub-objects:</p>

<pre>    plotarea
    legend
    title
    x_axis caption
    y_axis caption
</pre>
<p>Here are some examples:</p>

<pre>    $chart-&gt;set_plotarea(
        layout =&gt; {
            x      =&gt; 0.35,
            y      =&gt; 0.26,
            width  =&gt; 0.62,
            height =&gt; 0.50,
        }
    );
    $chart-&gt;set_legend(
        layout =&gt; {
            x      =&gt; 0.80,
            y      =&gt; 0.37,
            width  =&gt; 0.12,
            height =&gt; 0.25,
        }
    );
    $chart-&gt;set_title(
        name   =&gt; 'Title',
        layout =&gt; {
            x =&gt; 0.42,
            y =&gt; 0.14,
        }
    );
    $chart-&gt;set_x_axis(
        name        =&gt; 'X axis',
        name_layout =&gt; {
            x =&gt; 0.34,
            y =&gt; 0.85,
        }
    );
</pre>
<p>Note that it is only possible to change the width and height for the &quot;plotarea&quot; and &quot;legend&quot; objects. For the other text based objects the width and height are changed by the font dimensions.</p>
<p>The layout units must be a float in the range &quot;0 &lt; x &lt;= 1&quot; and are expressed as a percentage of the chart dimensions as shown below:</p>
<p>From this the layout units are calculated as follows:</p>

<pre>    layout:
        width  = w / W
        height = h / H
        x      = a / W
        y      = b / H
</pre>
<p>These units are slightly cumbersome but are required by Excel so that the chart object positions remain relative to each other if the chart is resized by the user.</p>
<p>Note that for &quot;plotarea&quot; the origin is the top left corner in the plotarea itself and does not take into account the axes.</p> <h2>WORKSHEET METHODS</h2>
<p>In Excel a chartsheet (i.e, a chart that isn't embedded) shares properties with data worksheets such as tab selection, headers, footers, margins, and print properties.</p>
<p>In Excel::Writer::XLSX you can set chartsheet properties using the same methods that are used for Worksheet objects.</p>
<p>The following Worksheet methods are also available through a non-embedded Chart object:</p>

<pre>    get_name()
    activate()
    select()
    hide()
    set_first_sheet()
    protect()
    set_zoom()
    set_tab_color()
    set_landscape()
    set_portrait()
    set_paper()
    set_margins()
    set_header()
    set_footer()
</pre>
<p>See Excel::Writer::XLSX for a detailed explanation of these methods.</p> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates some of the available features when creating a chart.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $bold      = $workbook-&gt;add_format( bold =&gt; 1 );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Number', 'Batch 1', 'Batch 2' ];
    my $data = [
        [ 2,  3,  4,  5,  6,  7 ],
        [ 10, 40, 50, 20, 10, 50 ],
        [ 30, 60, 70, 50, 40, 30 ],
    ];
    $worksheet-&gt;write( 'A1', $headings, $bold );
    $worksheet-&gt;write( 'A2', $data );
    # Create a new chart object. In this case an embedded chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'column', embedded =&gt; 1 );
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
    # Set an Excel chart style. Blue colors with white outline and shadow.
    $chart-&gt;set_style( 11 );
    # Insert the chart into the worksheet (with an offset).
    $worksheet-&gt;insert_chart( 'D2', $chart, { x_offset =&gt; 25, y_offset =&gt; 10 } );
    $workbook-&gt;close();
    __END__
</pre> <h2>Value and Category Axes</h2>
<p>Excel differentiates between a chart axis that is used for series <b>categories</b> and an axis that is used for series <b>values</b>.</p>
<p>In the example above the X axis is the category axis and each of the values is evenly spaced. The Y axis (in this case) is the value axis and points are displayed according to their value.</p>
<p>Since Excel treats the axes differently it also handles their formatting differently and exposes different properties for each.</p>
<p>As such some of &quot;Excel::Writer::XLSX&quot; axis properties can be set for a value axis, some can be set for a category axis and some properties can be set for both.</p>
<p>For example the &quot;min&quot; and &quot;max&quot; properties can only be set for value axes and &quot;reverse&quot; can be set for both. The type of axis that a property applies to is shown in the set_x_axis() section of the documentation above.</p>
<p>Some charts such as &quot;Scatter&quot; and &quot;Stock&quot; have two value axes.</p>
<p>Date Axes are a special type of category axis which are explained below.</p> <h2>Date Category Axes</h2>
<p>Date Category Axes are category axes that display time or date information. In Excel::Writer::XLSX Date Category Axes are set using the &quot;date_axis&quot; option:</p>

<pre>    $chart-&gt;set_x_axis( date_axis =&gt; 1 );
</pre>
<p>In general you should also specify a number format for a date axis although Excel will usually default to the same format as the data being plotted:</p>

<pre>    $chart-&gt;set_x_axis(
        date_axis         =&gt; 1,
        num_format        =&gt; 'dd/mm/yyyy',
    );
</pre>
<p>Excel doesn't normally allow minimum and maximum values to be set for category axes. However, date axes are an exception. The &quot;min&quot; and &quot;max&quot; values should be set as Excel times or dates:</p>

<pre>    $chart-&gt;set_x_axis(
        date_axis         =&gt; 1,
        min               =&gt; $worksheet-&gt;convert_date_time('2013-01-02T'),
        max               =&gt; $worksheet-&gt;convert_date_time('2013-01-09T'),
        num_format        =&gt; 'dd/mm/yyyy',
    );
</pre>
<p>For date axes it is also possible to set the type of the major and minor units:</p>

<pre>    $chart-&gt;set_x_axis(
        date_axis         =&gt; 1,
        minor_unit        =&gt; 4,
        minor_unit_type   =&gt; 'months',
        major_unit        =&gt; 1,
        major_unit_type   =&gt; 'years',
        num_format        =&gt; 'dd/mm/yyyy',
    );
</pre> <h2>Secondary Axes</h2>
<p>It is possible to add a secondary axis of the same type to a chart by setting the &quot;y2_axis&quot; or &quot;x2_axis&quot; property of the series:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart_secondary_axis.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # Add the worksheet data that the charts will refer to.
    my $data = [
        [ 2,  3,  4,  5,  6,  7 ],
        [ 10, 40, 50, 20, 10, 50 ],
    ];
    $worksheet-&gt;write( 'A1', $data );
    # Create a new chart object. In this case an embedded chart.
    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure a series with a secondary axis
    $chart-&gt;add_series(
        values  =&gt; '=Sheet1!$A$1:$A$6',
        y2_axis =&gt; 1,
    );
    $chart-&gt;add_series(
        values =&gt; '=Sheet1!$B$1:$B$6',
    );
    # Insert the chart into the worksheet.
    $worksheet-&gt;insert_chart( 'D2', $chart );
    $workbook-&gt;close();
    __END__
</pre>
<p>It is also possible to have a secondary, combined, chart either with a shared or secondary axis, see below.</p> <h2>Combined Charts</h2>
<p>It is also possible to combine two different chart types, for example a column and line chart to create a Pareto chart using the Chart combine() method:</p>
<p>Here is a simpler example:</p>

<pre>    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'chart_combined.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $bold      = $workbook-&gt;add_format( bold =&gt; 1 );
    # Add the worksheet data that the charts will refer to.
    my $headings = [ 'Number', 'Batch 1', 'Batch 2' ];
    my $data = [
        [ 2,  3,  4,  5,  6,  7 ],
        [ 10, 40, 50, 20, 10, 50 ],
        [ 30, 60, 70, 50, 40, 30 ],
    ];
    $worksheet-&gt;write( 'A1', $headings, $bold );
    $worksheet-&gt;write( 'A2', $data );
    #
    # In the first example we will create a combined column and line chart.
    # They will share the same X and Y axes.
    #
    # Create a new column chart. This will use this as the primary chart.
    my $column_chart = $workbook-&gt;add_chart( type =&gt; 'column', embedded =&gt; 1 );
    # Configure the data series for the primary chart.
    $column_chart-&gt;add_series(
        name       =&gt; '=Sheet1!$B$1',
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
    );
    # Create a new column chart. This will use this as the secondary chart.
    my $line_chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure the data series for the secondary chart.
    $line_chart-&gt;add_series(
        name       =&gt; '=Sheet1!$C$1',
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$C$2:$C$7',
    );
    # Combine the charts.
    $column_chart-&gt;combine( $line_chart );
    # Add a chart title and some axis labels. Note, this is done via the
    # primary chart.
    $column_chart-&gt;set_title( name =&gt; 'Combined chart - same Y axis' );
    $column_chart-&gt;set_x_axis( name =&gt; 'Test number' );
    $column_chart-&gt;set_y_axis( name =&gt; 'Sample length (mm)' );
    # Insert the chart into the worksheet
    $worksheet-&gt;insert_chart( 'E2', $column_chart );
    $workbook-&gt;close();
</pre>
<p>The secondary chart can also be placed on a secondary axis using the methods shown in the previous section.</p>
<p>In this case it is just necessary to add a &quot;y2_axis&quot; parameter to the series and, if required, add a title using set_y2_axis() <b>of the secondary chart</b>. The following are the additions to the previous example to place the secondary chart on the secondary axis:</p>

<pre>    ...
    $line_chart-&gt;add_series(
        name       =&gt; '=Sheet1!$C$1',
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$C$2:$C$7',
        y2_axis    =&gt; 1,
    );
    ...
    # Note: the y2 properties are on the secondary chart.
    $line_chart2-&gt;set_y2_axis( name =&gt; 'Target length (mm)' );
</pre>
<p>The examples above use the concept of a <i>primary</i> and <i>secondary</i> chart. The primary chart is the chart that defines the primary X and Y axis. It is also used for setting all chart properties apart from the secondary data series. For example the chart title and axes properties should be set via the primary chart (except for the the secondary &quot;y2&quot; axis properties which should be applied to the secondary chart).</p>
<p>See also &quot;chart_combined.pl&quot; and &quot;chart_pareto.pl&quot; examples in the distro for more detailed examples.</p>
<p>There are some limitations on combined charts:</p>
<ul> <li>Pie charts cannot currently be combined.</li> <li>Scatter charts cannot currently be used as a primary chart but they can be used as a secondary chart.</li> <li>Bar charts can only combined secondary charts on a secondary axis. This is an Excel limitation.</li>
</ul> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
