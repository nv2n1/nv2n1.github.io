---
title: "Spreadsheet::WriteExcel::Chart(3)"
name: "spreadsheet-writeexcel-chart"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-writeexcel-chart/"
description: "Chart – A writer class for Excel Charts."
---

<p>Chart – A writer class for Excel Charts.</p> <h2>SYNOPSIS</h2>
<p>To create a simple Excel file with a chart using Spreadsheet::WriteExcel:</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new( 'chart.xls' );
    my $worksheet = $workbook-&gt;add_worksheet();
    my $chart     = $workbook-&gt;add_chart( type =&gt; 'column' );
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
<p>The &quot;Chart&quot; module is an abstract base class for modules that implement charts in Spreadsheet::WriteExcel. The information below is applicable to all of the available subclasses.</p>
<p>The &quot;Chart&quot; module isn't used directly, a chart object is created via the Workbook &quot;add_chart()&quot; method where the chart type is specified:</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'column' );
</pre>
<p>Currently the supported chart types are:</p>
<ul> <li>&quot;area&quot;: Creates an Area (filled line) style chart. See Spreadsheet::WriteExcel::Chart::Area.</li> <li>&quot;bar&quot;: Creates a Bar style (transposed histogram) chart. See Spreadsheet::WriteExcel::Chart::Bar.</li> <li>&quot;column&quot;: Creates a column style (histogram) chart. See Spreadsheet::WriteExcel::Chart::Column.</li> <li>&quot;line&quot;: Creates a Line style chart. See Spreadsheet::WriteExcel::Chart::Line.</li> <li>&quot;pie&quot;: Creates an Pie style chart. See Spreadsheet::WriteExcel::Chart::Pie.</li> <li>&quot;scatter&quot;: Creates an Scatter style chart. See Spreadsheet::WriteExcel::Chart::Scatter.</li> <li>&quot;stock&quot;: Creates an Stock style chart. See Spreadsheet::WriteExcel::Chart::Stock.</li>
</ul>
<p>More charts and sub-types will be supported in time. See the &quot;TODO&quot; section.</p>
<p>Methods that are common to all chart types are documented below.</p> <h2>CHART METHODS</h2> <h3><b>add_series()</b></h3>
<p>In an Excel chart a &quot;series&quot; is a collection of information such as values, x-axis labels and the name that define which data is plotted. These settings are displayed when you select the &quot;Chart -&gt; Source Data...&quot; menu option.</p>
<p>With a Spreadsheet::WriteExcel chart object the &quot;add_series()&quot; method is used to set the properties for a series:</p>

<pre>    $chart-&gt;add_series(
        categories    =&gt; '=Sheet1!$A$2:$A$10',
        values        =&gt; '=Sheet1!$B$2:$B$10',
        name          =&gt; 'Series name',
        name_formula  =&gt; '=Sheet1!$B$1',
    );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;values&quot; <p>This is the most important property of a series and must be set for every chart object. It links the chart with the worksheet data that it displays. Note the format that should be used for the formula. See &quot;Working with Cell Ranges&quot;.</p> </li> <li>&quot;categories&quot; <p>This sets the chart category labels. The category is more or less the same as the X-axis. In most chart types the &quot;categories&quot; property is optional and the chart will just assume a sequential series from &quot;1 .. n&quot;.</p> </li> <li>&quot;name&quot; <p>Set the name for the series. The name is displayed in the chart legend and in the formula bar. The name property is optional and if it isn't supplied will default to &quot;Series 1 .. n&quot;.</p> </li> <li>&quot;name_formula&quot; <p>Optional, can be used to link the name to a worksheet cell. See &quot;Chart names and links&quot;.</p> </li>
</ul>
<p>You can add more than one series to a chart, in fact some chart types such as &quot;stock&quot; require it. The series numbering and order in the final chart is the same as the order in which that are added.</p>

<pre>    # Add the first series.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$B$2:$B$7',
        name       =&gt; 'Test data series 1',
    );
    # Add another series. Category is the same but values are different.
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$7',
        values     =&gt; '=Sheet1!$C$2:$C$7',
        name       =&gt; 'Test data series 2',
    );
</pre> <h3><b>set_x_axis()</b></h3>
<p>The &quot;set_x_axis()&quot; method is used to set properties of the X axis.</p>

<pre>    $chart-&gt;set_x_axis( name =&gt; 'Sample length (m)' );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;name&quot; <p>Set the name (title or caption) for the axis. The name is displayed below the X axis. This property is optional. The default is to have no axis name.</p> </li> <li>&quot;name_formula&quot; <p>Optional, can be used to link the name to a worksheet cell. See &quot;Chart names and links&quot;.</p> </li>
</ul>
<p>Additional axis properties such as range, divisions and ticks will be made available in later releases. See the &quot;TODO&quot; section.</p> <h3><b>set_y_axis()</b></h3>
<p>The &quot;set_y_axis()&quot; method is used to set properties of the Y axis.</p>

<pre>    $chart-&gt;set_y_axis( name =&gt; 'Sample weight (kg)' );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;name&quot; <p>Set the name (title or caption) for the axis. The name is displayed to the left of the Y axis. This property is optional. The default is to have no axis name.</p> </li> <li>&quot;name_formula&quot; <p>Optional, can be used to link the name to a worksheet cell. See &quot;Chart names and links&quot;.</p> </li>
</ul>
<p>Additional axis properties such as range, divisions and ticks will be made available in later releases. See the &quot;TODO&quot; section.</p> <h3><b>set_title()</b></h3>
<p>The &quot;set_title()&quot; method is used to set properties of the chart title.</p>

<pre>    $chart-&gt;set_title( name =&gt; 'Year End Results' );
</pre>
<p>The properties that can be set are:</p>
<ul> <li>&quot;name&quot; <p>Set the name (title) for the chart. The name is displayed above the chart. This property is optional. The default is to have no chart title.</p> </li> <li>&quot;name_formula&quot; <p>Optional, can be used to link the name to a worksheet cell. See &quot;Chart names and links&quot;.</p> </li>
</ul> <h3><b>set_legend()</b></h3>
<p>The &quot;set_legend()&quot; method is used to set properties of the chart legend.</p>

<pre>    $chart-&gt;set_legend( position =&gt; 'none' );
</pre>
<p>The properties that can be set are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;position&quot; <p>Set the position of the chart legend.</p>  <pre>    $chart-&gt;set_legend( position =&gt; 'none' );
    </pre> <p>The default legend position is &quot;bottom&quot;. The currently supported chart positions are:</p>  <pre>    none
    bottom
    </pre> <p>The other legend positions will be added soon.</p> </dd>
</dl> <h3><b>set_chartarea()</b></h3>
<p>The &quot;set_chartarea()&quot; method is used to set the properties of the chart area. In Excel the chart area is the background area behind the chart.</p>
<p>The properties that can be set are:</p>
<ul> <li>&quot;color&quot; <p>Set the colour of the chart area. The Excel default chart area color is 'white', index 9. See &quot;Chart object colours&quot;.</p> </li> <li>&quot;line_color&quot; <p>Set the colour of the chart area border line. The Excel default border line colour is 'black', index 9. See &quot;Chart object colours&quot;.</p> </li> <li>&quot;line_pattern&quot; <p>Set the pattern of the of the chart area border line. The Excel default pattern is 'none', index 0 for a chart sheet and 'solid', index 1, for an embedded chart. See &quot;Chart line patterns&quot;.</p> </li> <li>&quot;line_weight&quot; <p>Set the weight of the of the chart area border line. The Excel default weight is 'narrow', index 2. See &quot;Chart line weights&quot;.</p> </li>
</ul>
<p>Here is an example of setting several properties:</p>

<pre>    $chart-&gt;set_chartarea(
        color        =&gt; 'red',
        line_color   =&gt; 'black',
        line_pattern =&gt; 2,
        line_weight  =&gt; 3,
    );
</pre>
<p>Note, for chart sheets the chart area border is off by default. For embedded charts this is on by default.</p> <h3><b>set_plotarea()</b></h3>
<p>The &quot;set_plotarea()&quot; method is used to set properties of the plot area of a chart. In Excel the plot area is the area between the axes on which the chart series are plotted.</p>
<p>The properties that can be set are:</p>
<ul> <li>&quot;visible&quot; <p>Set the visibility of the plot area. The default is 1 for visible. Set to 0 to hide the plot area and have the same colour as the background chart area.</p> </li> <li>&quot;color&quot; <p>Set the colour of the plot area. The Excel default plot area color is 'silver', index 23. See &quot;Chart object colours&quot;.</p> </li> <li>&quot;line_color&quot; <p>Set the colour of the plot area border line. The Excel default border line colour is 'gray', index 22. See &quot;Chart object colours&quot;.</p> </li> <li>&quot;line_pattern&quot; <p>Set the pattern of the of the plot area border line. The Excel default pattern is 'solid', index 1. See &quot;Chart line patterns&quot;.</p> </li> <li>&quot;line_weight&quot; <p>Set the weight of the of the plot area border line. The Excel default weight is 'narrow', index 2. See &quot;Chart line weights&quot;.</p> </li>
</ul>
<p>Here is an example of setting several properties:</p>

<pre>    $chart-&gt;set_plotarea(
        color        =&gt; 'red',
        line_color   =&gt; 'black',
        line_pattern =&gt; 2,
        line_weight  =&gt; 3,
    );
</pre> <h2>WORKSHEET METHODS</h2>
<p>In Excel a chart sheet (i.e, a chart that isn't embedded) shares properties with data worksheets such as tab selection, headers, footers, margins and print properties.</p>
<p>In Spreadsheet::WriteExcel you can set chart sheet properties using the same methods that are used for Worksheet objects.</p>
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
<p>See Spreadsheet::WriteExcel for a detailed explanation of these methods.</p> <h2>EXAMPLE</h2>
<p>Here is a complete example that demonstrates some of the available features when creating a chart.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new( 'chart_area.xls' );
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
    my $chart = $workbook-&gt;add_chart( type =&gt; 'area', embedded =&gt; 1 );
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
</pre> <h2>Chart object colours</h2>
<p>Many of the chart objects supported by Spreadsheet::WriteExcl allow the default colours to be changed. Excel provides a palette of 56 colours and in Spreadsheet::WriteExcel these colours are accessed via their palette index in the range 8..63.</p>
<p>The most commonly used colours can be accessed by name or index.</p>

<pre>    black   =&gt;   8,    green    =&gt;  17,    navy     =&gt;  18,
    white   =&gt;   9,    orange   =&gt;  53,    pink     =&gt;  33,
    red     =&gt;  10,    gray     =&gt;  23,    purple   =&gt;  20,
    blue    =&gt;  12,    lime     =&gt;  11,    silver   =&gt;  22,
    yellow  =&gt;  13,    cyan     =&gt;  15,
    brown   =&gt;  16,    magenta  =&gt;  14,
</pre>
<p>For example the following are equivalent.</p>

<pre>    $chart-&gt;set_plotarea( color =&gt; 10    );
    $chart-&gt;set_plotarea( color =&gt; 'red' );
</pre>
<p>The colour palette is shown in &quot;palette.html&quot; in the &quot;docs&quot; directory of the distro. An Excel version of the palette can be generated using &quot;colors.pl&quot; in the &quot;examples&quot; directory.</p>
<p>User defined colours can be set using the &quot;set_custom_color()&quot; workbook method. This and other aspects of using colours are discussed in the &quot;Colours in Excel&quot; section of the main Spreadsheet::WriteExcel documentation: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel/lib/Spreadsheet/WriteExcel.pm#COLOURS_IN_EXCEL&gt;.</p> <h2>Chart line patterns</h2>
<p>Chart lines patterns can be set using either an index or a name:</p>

<pre>    $chart-&gt;set_plotarea( weight =&gt; 2      );
    $chart-&gt;set_plotarea( weight =&gt; 'dash' );
</pre>
<p>Chart lines have 9 possible patterns are follows:</p>

<pre>    'none'         =&gt; 0,
    'solid'        =&gt; 1,
    'dash'         =&gt; 2,
    'dot'          =&gt; 3,
    'dash-dot'     =&gt; 4,
    'dash-dot-dot' =&gt; 5,
    'medium-gray'  =&gt; 6,
    'dark-gray'    =&gt; 7,
    'light-gray'   =&gt; 8,
</pre>
<p>The patterns 1-8 are shown in order in the drop down dialog boxes in Excel. The default pattern is 'solid', index 1.</p> <h2>Chart line weights</h2>
<p>Chart lines weights can be set using either an index or a name:</p>

<pre>    $chart-&gt;set_plotarea( weight =&gt; 1          );
    $chart-&gt;set_plotarea( weight =&gt; 'hairline' );
</pre>
<p>Chart lines have 4 possible weights are follows:</p>

<pre>    'hairline' =&gt; 1,
    'narrow'   =&gt; 2,
    'medium'   =&gt; 3,
    'wide'     =&gt; 4,
</pre>
<p>The weights 1-4 are shown in order in the drop down dialog boxes in Excel. The default weight is 'narrow', index 2.</p> <h2>Chart names and links</h2>
<p>The add_series()), &quot;set_x_axis()&quot;, &quot;set_y_axis()&quot; and &quot;set_title()&quot; methods all support a &quot;name&quot; property. In general these names can be either a static string or a link to a worksheet cell. If you choose to use the &quot;name_formula&quot; property to specify a link then you should also the &quot;name&quot; property. This isn't strictly required by Excel but some third party applications expect it to be present.</p>

<pre>    $chart-&gt;set_title(
        name          =&gt; 'Year End Results',
        name_formula  =&gt; '=Sheet1!$C$1',
    );
</pre>
<p>These links should be used sparingly since they aren't commonly used in Excel charts.</p> <h2>Chart names and Unicode</h2>
<p>The add_series()), &quot;set_x_axis()&quot;, &quot;set_y_axis()&quot; and &quot;set_title()&quot; methods all support a &quot;name&quot; property. These names can be UTF8 strings if you are using perl 5.8+.</p>

<pre>    # perl 5.8+ example:
    my $smiley = &quot;\x{263A}&quot;;
    $chart-&gt;set_title( name =&gt; &quot;Best. Results. Ever! $smiley&quot; );
</pre>
<p>For older perls you write Unicode strings as UTF-16BE by adding a &quot;name_encoding&quot; property:</p>

<pre>    # perl 5.005 example:
    my $utf16be_name = pack 'n', 0x263A;
    $chart-&gt;set_title(
        name          =&gt; $utf16be_name,
        name_encoding =&gt; 1,
    );
</pre>
<p>This methodology is explained in the &quot;UNICODE IN EXCEL&quot; section of Spreadsheet::WriteExcel but is semi-deprecated. If you are using Unicode the easiest option is to just use UTF8 in perl 5.8+.</p> <h2>Working with Cell Ranges</h2>
<p>In the section on &quot;add_series()&quot; it was noted that the series must be defined using a range formula:</p>

<pre>    $chart-&gt;add_series( values =&gt; '=Sheet1!$B$2:$B$10' );
</pre>
<p>The worksheet name must be specified (even for embedded charts) and the cell references must be &quot;absolute&quot; references, i.e., they must contain &quot;$&quot; signs. This is the format that is required by Excel for chart references.</p>
<p>Since it isn't very convenient to work with this type of string programmatically the Spreadsheet::WriteExcel::Utility module, which is included with Spreadsheet::WriteExcel, provides a function called &quot;xl_range_formula()&quot; to convert from zero based row and column cell references to an A1 style formula string.</p>
<p>The syntax is:</p>

<pre>    xl_range_formula($sheetname, $row_1, $row_2, $col_1, $col_2)
</pre>
<p>If you include it in your program, using the standard import syntax, you can use the function as follows:</p>

<pre>    # Include the Utility module or just the function you need.
    use Spreadsheet::WriteExcel::Utility qw( xl_range_formula );
    ...
    # Then use it as required.
    $chart-&gt;add_series(
        categories    =&gt; xl_range_formula( 'Sheet1', 1, 9, 0, 0 ),
        values        =&gt; xl_range_formula( 'Sheet1', 1, 9, 1, 1 ),
    );
    # Which is the same as:
    $chart-&gt;add_series(
        categories    =&gt; '=Sheet1!$A$2:$A$10',
        values        =&gt; '=Sheet1!$B$2:$B$10',
    );
</pre>
<p>See Spreadsheet::WriteExcel::Utility for more details.</p> <h2>TODO</h2>
<p>Charts in Spreadsheet::WriteExcel are a work in progress. More chart types and features will be added in time. Please be patient. Even a small feature can take a week or more to implement, test and document.</p>
<p>Features that are on the TODO list and will be added are:</p>
<ul> <li>Chart sub-types.</li> <li>Colours and formatting options. For now you will have to make do with the default Excel colours and formats.</li> <li>Axis controls, gridlines.</li> <li>3D charts.</li> <li>Embedded data in charts for third party application support. See Known Issues.</li> <li>Additional chart types such as Bubble and Radar. Send an email if you are interested in other types and they will be added to the queue.</li>
</ul>
<p>If you are interested in sponsoring a feature let me know.</p> <h2>KNOWN ISSUES</h2>
<ul> <li>Currently charts don't contain embedded data from which the charts can be rendered. Excel and most other third party applications ignore this and read the data via the links that have been specified. However, some applications may complain or not render charts correctly. The preview option in Mac OS X is an known example. This will be fixed in a later release.</li> <li>When there are several charts with titles set in a workbook some of the titles may display at a font size of 10 instead of the default 12 until another chart with the title set is viewed.</li> <li>Stock (and other) charts should have the X-axis dates aligned at an angle for clarity. This will be fixed at a later stage.</li>
</ul> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMX, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
