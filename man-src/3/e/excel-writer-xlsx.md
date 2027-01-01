---
title: "Excel::Writer::XLSX(3)"
name: "excel-writer-xlsx"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx/"
description: "Excel::Writer::XLSX – Create a new file in the Excel 2007+ XLSX format."
---

<p>Excel::Writer::XLSX – Create a new file in the Excel 2007+ XLSX format.</p> <h2>SYNOPSIS</h2>
<p>To write a string, a formatted string, a number and a formula to the first worksheet in an Excel workbook called perl.xlsx:</p><pre><code>    use Excel::Writer::XLSX;
    # Create a new Excel workbook
    my $workbook = Excel::Writer::XLSX-&gt;new( 'perl.xlsx' );
    # Add a worksheet
    $worksheet = $workbook-&gt;add_worksheet();
    #  Add and define a format
    $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color( 'red' );
    $format-&gt;set_align( 'center' );
    # Write a formatted and unformatted string, row and column notation.
    $col = $row = 0;
    $worksheet-&gt;write( $row, $col, 'Hi Excel!', $format );
    $worksheet-&gt;write( 1, $col, 'Hi Excel!' );
    # Write a number and a formula using A1 notation
    $worksheet-&gt;write( 'A3', 1.2345 );
    $worksheet-&gt;write( 'A4', '=SIN(PI()/4)' );
    $workbook-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Excel::Writer::XLSX&quot; module can be used to create an Excel file in the 2007+ XLSX format.</p>
<p>Multiple worksheets can be added to a workbook and formatting can be applied to cells. Text, numbers, and formulas can be written to the cells.</p> <h2>Excel::Writer::XLSX and Spreadsheet::WriteExcel</h2>
<p>&quot;Excel::Writer::XLSX&quot; uses the same interface as the Spreadsheet::WriteExcel module which produces an Excel file in binary XLS format.</p> <h2>QUICK START</h2>
<p>Excel::Writer::XLSX tries to provide an interface to as many of Excel's features as possible. As a result there is a lot of documentation to accompany the interface and it can be difficult at first glance to see what it important and what is not. So for those of you who prefer to assemble Ikea furniture first and then read the instructions, here are four easy steps:</p>
<p>1. Create a new Excel <i>workbook</i> (i.e. file) using new().</p>
<p>2. Add a worksheet to the new workbook using add_worksheet().</p>
<p>3. Write to the worksheet using write().</p>
<p>4. close() the file.</p>
<p>Like this:</p>

<pre>    use Excel::Writer::XLSX;                                   # Step 0
    my $workbook = Excel::Writer::XLSX-&gt;new( 'perl.xlsx' );    # Step 1
    $worksheet = $workbook-&gt;add_worksheet();                   # Step 2
    $worksheet-&gt;write( 'A1', 'Hi Excel!' );                    # Step 3
    $workbook-&gt;close();                                        # Step 4
</pre>
<p>This will create an Excel file called &quot;perl.xlsx&quot; with a single worksheet and the text 'Hi Excel!' in the relevant cell. And that's it. Okay, so there is actually a zeroth step as well, but &quot;use module&quot; goes without saying. There are many examples that come with the distribution and which you can use to get you started. See &quot;EXAMPLES&quot;.</p>
<p>Those of you who read the instructions first and assemble the furniture afterwards will know how to proceed. ;-)</p> <h2>WORKBOOK METHODS</h2>
<p>The Excel::Writer::XLSX module provides an object oriented interface to a new Excel workbook. The following methods are available through a new workbook.</p>

<pre>    new()
    add_worksheet()
    add_format()
    add_chart()
    add_shape()
    add_vba_project()
    set_vba_name()
    close()
    set_properties()
    set_custom_property()
    define_name()
    set_tempdir()
    set_custom_color()
    sheets()
    get_worksheet_by_name()
    set_1904()
    set_optimization()
    set_calc_mode()
    get_default_url_format()
    read_only_recommended()
</pre>
<p>If you are unfamiliar with object oriented interfaces or the way that they are implemented in Perl have a look at &quot;perlobj&quot; and &quot;perltoot&quot; in the main Perl documentation.</p> <h3><b>new()</b></h3>
<p>A new Excel workbook is created using the new() constructor which accepts either a filename or a filehandle as a parameter. The following example creates a new Excel file based on a filename:</p>

<pre>    my $workbook  = Excel::Writer::XLSX-&gt;new( 'filename.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    $worksheet-&gt;write( 0, 0, 'Hi Excel!' );
    $workbook-&gt;close();
</pre>
<p>Here are some other examples of using new() with filenames:</p>

<pre>    my $workbook1 = Excel::Writer::XLSX-&gt;new( $filename );
    my $workbook2 = Excel::Writer::XLSX-&gt;new( '/tmp/filename.xlsx' );
    my $workbook3 = Excel::Writer::XLSX-&gt;new( &quot;c:\\tmp\\filename.xlsx&quot; );
    my $workbook4 = Excel::Writer::XLSX-&gt;new( 'c:\tmp\filename.xlsx' );
</pre>
<p>The last two examples demonstrates how to create a file on DOS or Windows where it is necessary to either escape the directory separator &quot;\&quot; or to use single quotes to ensure that it isn't interpolated. For more information see &quot;perlfaq5: Why can't I use &quot;C:\temp\foo&quot; in DOS paths?&quot;.</p>
<p>It is recommended that the filename uses the extension &quot;.xlsx&quot; rather than &quot;.xls&quot; since the latter causes an Excel warning when used with the XLSX format.</p>
<p>The new() constructor returns a Excel::Writer::XLSX object that you can use to add worksheets and store data. It should be noted that although &quot;my&quot; is not specifically required it defines the scope of the new workbook variable and, in the majority of cases, ensures that the workbook is closed properly without explicitly calling the close() method.</p>
<p>If the file cannot be created, due to file permissions or some other reason, &quot;new&quot; will return &quot;undef&quot;. Therefore, it is good practice to check the return value of &quot;new&quot; before proceeding. As usual the Perl variable $! will be set if there is a file creation error. You will also see one of the warning messages detailed in &quot;DIAGNOSTICS&quot;:</p>

<pre>    my $workbook = Excel::Writer::XLSX-&gt;new( 'protected.xlsx' );
    die &quot;Problems creating new Excel file: $!&quot; unless defined $workbook;
</pre>
<p>You can also pass a valid filehandle to the new() constructor. For example in a CGI program you could do something like this:</p>

<pre>    binmode( STDOUT );
    my $workbook = Excel::Writer::XLSX-&gt;new( \*STDOUT );
</pre>
<p>The requirement for binmode() is explained below.</p>
<p>See also, the &quot;cgi.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>In &quot;mod_perl&quot; programs where you will have to do something like the following:</p>

<pre>    # mod_perl 1
    ...
    tie *XLSX, 'Apache';
    binmode( XLSX );
    my $workbook = Excel::Writer::XLSX-&gt;new( \*XLSX );
    ...
    # mod_perl 2
    ...
    tie *XLSX =&gt; $r;    # Tie to the Apache::RequestRec object
    binmode( *XLSX );
    my $workbook = Excel::Writer::XLSX-&gt;new( \*XLSX );
    ...
</pre>
<p>See also, the &quot;mod_perl1.pl&quot; and &quot;mod_perl2.pl&quot; programs in the &quot;examples&quot; directory of the distro.</p>
<p>Filehandles can also be useful if you want to stream an Excel file over a socket or if you want to store an Excel file in a scalar.</p>
<p>For example here is a way to write an Excel file to a scalar:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    open my $fh, '&gt;', \my $str or die &quot;Failed to open filehandle: $!&quot;;
    my $workbook  = Excel::Writer::XLSX-&gt;new( $fh );
    my $worksheet = $workbook-&gt;add_worksheet();
    $worksheet-&gt;write( 0, 0, 'Hi Excel!' );
    $workbook-&gt;close();
    # The Excel file in now in $str. Remember to binmode() the output
    # filehandle before printing it.
    binmode STDOUT;
    print $str;
</pre>
<p>See also the &quot;write_to_scalar.pl&quot; and &quot;filehandle.pl&quot; programs in the &quot;examples&quot; directory of the distro.</p>
<p><b>Note about the requirement for</b> binmode(). An Excel file is comprised of binary data. Therefore, if you are using a filehandle you should ensure that you binmode() it prior to passing it to new().You should do this regardless of whether you are on a Windows platform or not.</p>
<p>You don't have to worry about binmode() if you are using filenames instead of filehandles. Excel::Writer::XLSX performs the binmode() internally when it converts the filename to a filehandle. For more information about binmode() see &quot;perlfunc&quot; and &quot;perlopentut&quot; in the main Perl documentation.</p> <h3>add_worksheet( $sheetname )</h3>
<p>At least one worksheet should be added to a new workbook. A worksheet is used to write data into cells:</p>

<pre>    $worksheet1 = $workbook-&gt;add_worksheet();               # Sheet1
    $worksheet2 = $workbook-&gt;add_worksheet( 'Foglio2' );    # Foglio2
    $worksheet3 = $workbook-&gt;add_worksheet( 'Data' );       # Data
    $worksheet4 = $workbook-&gt;add_worksheet();               # Sheet4
</pre>
<p>If $sheetname is not specified the default Excel convention will be followed, i.e. Sheet1, Sheet2, etc.</p>
<p>The worksheet name must be a valid Excel worksheet name, i.e:</p>
<ul> <li>It must be less than 32 characters.</li> <li>It cannot contain any of the following characters: &quot;[ ] : * ? / \&quot;</li> <li>It cannot start or end with an apostrophe.</li> <li>It cannot be the same as an existing worksheet name (or a case insensitive variant).</li>
</ul>
<p>Note, the sheetname should not be &quot;History&quot; (case insensitive) which is reserved in English language versions of Excel. Non-English versions may have restrictions on the equivalent word.</p>
<p>See the Excel worksheet naming rules at &lt;https://support.office.com/en-ie/article/rename-a-worksheet-3f1f7148-ee83-404d-8ef0-9ff99fbad1f9&gt;.</p> <h3>add_format( %properties )</h3>
<p>The add_format() method can be used to create new Format objects which are used to apply formatting to a cell. You can either define the properties at creation time via a hash of property values or later via method calls.</p>

<pre>    $format1 = $workbook-&gt;add_format( %props );    # Set properties at creation
    $format2 = $workbook-&gt;add_format();            # Set properties later
</pre>
<p>See the &quot;CELL FORMATTING&quot; section for more details about Format properties and how to set them.</p> <h3>add_chart( %properties )</h3>
<p>This method is use to create a new chart either as a standalone worksheet (the default) or as an embeddable object that can be inserted into a worksheet via the insert_chart() Worksheet method.</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'column' );
</pre>
<p>The properties that can be set are:</p>

<pre>    type     (required)
    subtype  (optional)
    name     (optional)
    embedded (optional)
</pre>
<ul> <li>&quot;type&quot; <p>This is a required parameter. It defines the type of chart that will be created.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line' );
    </pre> <p>The available types are:</p>  <pre>    area
    bar
    column
    line
    pie
    doughnut
    scatter
    stock
    </pre> </li> <li>&quot;subtype&quot; <p>Used to define a chart subtype where available.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'bar', subtype =&gt; 'stacked' );
    </pre> <p>See the Excel::Writer::XLSX::Chart documentation for a list of available chart subtypes.</p> </li> <li>&quot;name&quot; <p>Set the name for the chart sheet. The name property is optional and if it isn't supplied will default to &quot;Chart1 .. n&quot;. The name must be a valid Excel worksheet name. See add_worksheet() for more details on valid sheet names. The &quot;name&quot; property can be omitted for embedded charts.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', name =&gt; 'Results Chart' );
    </pre> </li> <li>&quot;embedded&quot; <p>Specifies that the Chart object will be inserted in a worksheet via the insert_chart() Worksheet method. It is an error to try insert a Chart that doesn't have this flag set.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure the chart.
    ...
    # Insert the chart into the a worksheet.
    $worksheet-&gt;insert_chart( 'E2', $chart );
    </pre> </li>
</ul>
<p>See Excel::Writer::XLSX::Chart for details on how to configure the chart object once it is created. See also the &quot;chart_*.pl&quot; programs in the examples directory of the distro.</p> <h3>add_shape( %properties )</h3>
<p>The add_shape() method can be used to create new shapes that may be inserted into a worksheet.</p>
<p>You can either define the properties at creation time via a hash of property values or later via method calls.</p>

<pre>    # Set properties at creation.
    $plus = $workbook-&gt;add_shape(
        type   =&gt; 'plus',
        id     =&gt; 3,
        width  =&gt; $pw,
        height =&gt; $ph
    );
    # Default rectangle shape. Set properties later.
    $rect =  $workbook-&gt;add_shape();
</pre>
<p>See Excel::Writer::XLSX::Shape for details on how to configure the shape object once it is created.</p>
<p>See also the &quot;shape*.pl&quot; programs in the examples directory of the distro.</p> <h3>add_vba_project( 'vbaProject.bin' )</h3>
<p>The add_vba_project() method can be used to add macros or functions to an Excel::Writer::XLSX file using a binary VBA project file that has been extracted from an existing Excel &quot;xlsm&quot; file.</p>

<pre>    my $workbook  = Excel::Writer::XLSX-&gt;new( 'file.xlsm' );
    $workbook-&gt;add_vba_project( './vbaProject.bin' );
</pre>
<p>The supplied &quot;extract_vba&quot; utility can be used to extract the required &quot;vbaProject.bin&quot; file from an existing Excel file:</p>

<pre>    $ extract_vba file.xlsm
    Extracted 'vbaProject.bin' successfully
</pre>
<p>Macros can be tied to buttons using the worksheet insert_button() method (see the &quot;WORKSHEET METHODS&quot; section for details):</p>

<pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro' } );
</pre>
<p>Note, Excel uses the file extension &quot;xlsm&quot; instead of &quot;xlsx&quot; for files that contain macros. It is advisable to follow the same convention.</p>
<p>See also the &quot;macros.pl&quot; example file and the &quot;WORKING WITH VBA MACROS&quot;.</p> <h3><b>set_vba_name()</b></h3>
<p>The set_vba_name() method can be used to set the VBA codename for the workbook. This is sometimes required when a &quot;vbaProject macro&quot; included via add_vba_project() refers to the workbook. The default Excel VBA name of &quot;ThisWorkbook&quot; is used if a user defined name isn't specified. See also &quot;WORKING WITH VBA MACROS&quot;.</p> <h3><b>close()</b></h3>
<p>In general your Excel file will be closed automatically when your program ends or when the Workbook object goes out of scope. However it is recommended to explicitly call the close() method close the Excel file and avoid the potential issues outlined below. The close() method is called like this:</p>

<pre>    $workbook-&gt;close();
</pre>
<p>The return value of close() is the same as that returned by perl when it closes the file created by new(). This allows you to handle error conditions in the usual way:</p>

<pre>    $workbook-&gt;close() or die &quot;Error closing file: $!&quot;;
</pre>
<p>An explicit close() is required if the file must be closed prior to performing some external action on it such as copying it, reading its size or attaching it to an email.</p>
<p>In addition, close() may be required to prevent perl's garbage collector from disposing of the Workbook, Worksheet and Format objects in the wrong order. Situations where this can occur are:</p>
<ul> <li>If my() was not used to declare the scope of a workbook variable created using new().</li> <li>If the new(), add_worksheet() or add_format() methods are called in subroutines.</li>
</ul>
<p>The reason for this is that Excel::Writer::XLSX relies on Perl's &quot;DESTROY&quot; mechanism to trigger destructor methods in a specific sequence. This may not happen in cases where the Workbook, Worksheet and Format variables are not lexically scoped or where they have different lexical scopes.</p>
<p>To avoid these issues it is recommended that you always close the Excel::Writer::XLSX filehandle using close().</p> <h3>set_size( $width, $height )</h3>
<p>The set_size() method can be used to set the size of a workbook window.</p>

<pre>    $workbook-&gt;set_size(1200, 800);
</pre>
<p>The Excel window size was used in Excel 2007 to define the width and height of a workbook window within the Multiple Document Interface (MDI). In later versions of Excel for Windows this interface was dropped. This method is currently only useful when setting the window size in Excel for Mac 2011. The units are pixels and the default size is 1073 x 644.</p>
<p>Note, this doesn't equate exactly to the Excel for Mac pixel size since it is based on the original Excel 2007 for Windows sizing.</p> <h3>set_tab_ratio( $tab_ratio )</h3>
<p>The set_tab_ratio() method can be used to set the ratio between worksheet tabs and the horizontal slider at the bottom of a workbook. This can be increased to give more room to the tabs or reduced to increase the size of the horizontal slider:</p>

<pre>    $workbook-&gt;set_tab_ratio(75);
</pre>
<p>The default value in Excel is 60.</p> <h3><b>set_properties()</b></h3>
<p>The &quot;set_properties&quot; method can be used to set the document properties of the Excel file created by &quot;Excel::Writer::XLSX&quot;. These properties are visible when you use the &quot;Office Button -&gt; Prepare -&gt; Properties&quot; option in Excel and are also available to external applications that read or index Windows files.</p>
<p>The properties should be passed in hash format as follows:</p>

<pre>    $workbook-&gt;set_properties(
        title    =&gt; 'This is an example spreadsheet',
        author   =&gt; 'John McNamara',
        comments =&gt; 'Created with Perl and Excel::Writer::XLSX',
    );
</pre>
<p>The properties that can be set are:</p>

<pre>    title
    subject
    author
    manager
    company
    category
    keywords
    comments
    status
    hyperlink_base
    created - File create date. Should be an aref of gmtime() values.
</pre>
<p>See also the &quot;properties.pl&quot; program in the examples directory of the distro.</p> <h3>set_custom_property( $name, $value, $type)</h3>
<p>The &quot;set_custom_property&quot; method can be used to set one of more custom document properties not covered by the set_properties() method above. These properties are visible when you use the &quot;Office Button -&gt; Prepare -&gt; Properties -&gt; Advanced Properties -&gt; Custom&quot; option in Excel and are also available to external applications that read or index Windows files.</p>
<p>The &quot;set_custom_property&quot; method takes 3 parameters:</p>

<pre>    $workbook-&gt; set_custom_property( $name, $value, $type);
</pre>
<p>Where the available types are:</p>

<pre>    text
    date
    number
    bool
</pre>
<p>For example:</p>

<pre>    $workbook-&gt;set_custom_property( 'Checked by',      'Eve',                  'text'   );
    $workbook-&gt;set_custom_property( 'Date completed',  '2016-12-12T23:00:00Z', 'date'   );
    $workbook-&gt;set_custom_property( 'Document number', '12345' ,               'number' );
    $workbook-&gt;set_custom_property( 'Reference',       '1.2345',               'number' );
    $workbook-&gt;set_custom_property( 'Has review',      1,                      'bool'   );
    $workbook-&gt;set_custom_property( 'Signed off',      0,                      'bool'   );
    $workbook-&gt;set_custom_property( 'Department',      $some_string,           'text'   );
    $workbook-&gt;set_custom_property( 'Scale',           '1.2345678901234',      'number' );
</pre>
<p>Dates should by in ISO8601 &quot;yyyy-mm-ddThh:mm:ss.sssZ&quot; date format in Zulu time, as shown above.</p>
<p>The &quot;text&quot; and &quot;number&quot; types are optional since they can usually be inferred from the data:</p>

<pre>    $workbook-&gt;set_custom_property( 'Checked by', 'Eve'    );
    $workbook-&gt;set_custom_property( 'Reference',  '1.2345' );
</pre>
<p>The $name and $value parameters are limited to 255 characters by Excel.</p> <h3><b>define_name()</b></h3>
<p>This method is used to defined a name that can be used to represent a value, a single cell or a range of cells in a workbook.</p>
<p>For example to set a global/workbook name:</p>

<pre>    # Global/workbook names.
    $workbook-&gt;define_name( 'Exchange_rate', '=0.96' );
    $workbook-&gt;define_name( 'Sales',         '=Sheet1!$G$1:$H$10' );
</pre>
<p>It is also possible to define a local/worksheet name by prefixing the name with the sheet name using the syntax &quot;sheetname!definedname&quot;:</p>

<pre>    # Local/worksheet name.
    $workbook-&gt;define_name( 'Sheet2!Sales',  '=Sheet2!$G$1:$G$10' );
</pre>
<p>If the sheet name contains spaces or special characters you must enclose it in single quotes like in Excel:</p>

<pre>    $workbook-&gt;define_name( &quot;'New Data'!Sales&quot;,  '=Sheet2!$G$1:$G$10' );
</pre>
<p>See the defined_name.pl program in the examples dir of the distro.</p>
<p>Refer to the following to see Excel's syntax rules for defined names: &lt;http://office.microsoft.com/en-001/excel-help/define-and-use-names-in-formulas-HA010147120.aspx#BMsyntax_rules_for_names&gt;</p> <h3><b>set_tempdir()</b></h3>
<p>&quot;Excel::Writer::XLSX&quot; stores worksheet data in temporary files prior to assembling the final workbook.</p>
<p>The &quot;File::Temp&quot; module is used to create these temporary files. File::Temp uses &quot;File::Spec&quot; to determine an appropriate location for these files such as &quot;/tmp&quot; or &quot;c:\windows\temp&quot;. You can find out which directory is used on your system as follows:</p>

<pre>    perl -MFile::Spec -le &quot;print File::Spec-&gt;tmpdir()&quot;
</pre>
<p>If the default temporary file directory isn't accessible to your application, or doesn't contain enough space, you can specify an alternative location using the set_tempdir() method:</p>

<pre>    $workbook-&gt;set_tempdir( '/tmp/writeexcel' );
    $workbook-&gt;set_tempdir( 'c:\windows\temp\writeexcel' );
</pre>
<p>The directory for the temporary file must exist, set_tempdir() will not create a new directory.</p> <h3>set_custom_color( $index, $red, $green, $blue )</h3>
<p>The method is maintained for backward compatibility with Spreadsheet::WriteExcel. Excel::Writer::XLSX programs don't require this method and colours can be specified using a Html style &quot;#RRGGBB&quot; value, see &quot;WORKING WITH COLOURS&quot;.</p> <h3>sheets( 0, 1, ... )</h3>
<p>The sheets() method returns a list, or a sliced list, of the worksheets in a workbook.</p>
<p>If no arguments are passed the method returns a list of all the worksheets in the workbook. This is useful if you want to repeat an operation on each worksheet:</p>

<pre>    for $worksheet ( $workbook-&gt;sheets() ) {
        print $worksheet-&gt;get_name();
    }
</pre>
<p>You can also specify a slice list to return one or more worksheet objects:</p>

<pre>    $worksheet = $workbook-&gt;sheets( 0 );
    $worksheet-&gt;write( 'A1', 'Hello' );
</pre>
<p>Or since the return value from sheets() is a reference to a worksheet object you can write the above example as:</p>

<pre>    $workbook-&gt;sheets( 0 )-&gt;write( 'A1', 'Hello' );
</pre>
<p>The following example returns the first and last worksheet in a workbook:</p>

<pre>    for $worksheet ( $workbook-&gt;sheets( 0, -1 ) ) {
        # Do something
    }
</pre>
<p>Array slices are explained in the &quot;perldata&quot; manpage.</p> <h3><b>get_worksheet_by_name()</b></h3>
<p>The get_worksheet_by_name() function return a worksheet or chartsheet object in the workbook using the sheetname:</p>

<pre>    $worksheet = $workbook-&gt;get_worksheet_by_name('Sheet1');
</pre> <h3><b>set_1904()</b></h3>
<p>Excel stores dates as real numbers where the integer part stores the number of days since the epoch and the fractional part stores the percentage of the day. The epoch can be either 1900 or 1904. Excel for Windows uses 1900 and Excel for Macintosh uses 1904. However, Excel on either platform will convert automatically between one system and the other.</p>
<p>Excel::Writer::XLSX stores dates in the 1900 format by default. If you wish to change this you can call the set_1904() workbook method. You can query the current value by calling the get_1904() workbook method. This returns 0 for 1900 and 1 for 1904.</p>
<p>See also &quot;DATES AND TIME IN EXCEL&quot; for more information about working with Excel's date system.</p>
<p>In general you probably won't need to use set_1904().</p> <h3><b>set_optimization()</b></h3>
<p>The set_optimization() method is used to turn on optimizations in the Excel::Writer::XLSX module. Currently there is only one optimization available and that is to reduce memory usage.</p>

<pre>    $workbook-&gt;set_optimization();
</pre>
<p>See &quot;SPEED AND MEMORY USAGE&quot; for more background information.</p>
<p>Note, that with this optimization turned on a row of data is written and then discarded when a cell in a new row is added via one of the Worksheet &quot;write_*()&quot; methods. As such data should be written in sequential row order once the optimization is turned on.</p>
<p>This method must be called before any calls to add_worksheet().</p> <h3>set_calc_mode( $mode )</h3>
<p>Set the calculation mode for formulas in the workbook. This is mainly of use for workbooks with slow formulas where you want to allow the user to calculate them manually.</p>
<p>The mode parameter can be one of the following strings:</p>
<dl> 
<dt>&quot;auto&quot;</dt> 
<dd>The default. Excel will re-calculate formulas when a formula or a value affecting the formula changes.</dd> 
<dt>&quot;manual&quot;</dt> 
<dd>Only re-calculate formulas when the user requires it. Generally by pressing F9.</dd> 
<dt>&quot;auto_except_tables&quot;</dt> 
<dd>Excel will automatically re-calculate formulas except for tables.</dd>
</dl> <h3><b>get_default_url_format()</b></h3>
<p>The get_default_url_format() method gets a copy of the default url format used when a user defined format isn't specified with the worksheet write_url() method. The format is the hyperlink style defined by Excel for the default theme:</p>

<pre>    my $url_format = $workbook-&gt;get_default_url_format();
</pre> <h3><b>read_only_recommended()</b></h3>
<p>The read_only_recommended() method can be used to set the Excel &quot;Read-only Recommended&quot; option that is available when saving a file. This presents the user of the file with an option to open it in &quot;read-only&quot; mode. This means that any changes to the file can't be saved back to the same file and must be saved to a new file. It can be set as follows:</p>

<pre>    $workbook-&gt;read_only_recommended();
</pre> <h2>WORKSHEET METHODS</h2>
<p>A new worksheet is created by calling the add_worksheet() method from a workbook object:</p>

<pre>    $worksheet1 = $workbook-&gt;add_worksheet();
    $worksheet2 = $workbook-&gt;add_worksheet();
</pre>
<p>The following methods are available through a new worksheet:</p>

<pre>    write()
    write_number()
    write_string()
    write_rich_string()
    keep_leading_zeros()
    write_blank()
    write_row()
    write_col()
    write_date_time()
    write_url()
    write_url_range()
    write_formula()
    write_boolean()
    write_comment()
    show_comments()
    set_comments_author()
    add_write_handler()
    insert_image()
    embed_image()
    insert_chart()
    insert_shape()
    insert_button()
    data_validation()
    conditional_formatting()
    add_sparkline()
    add_table()
    get_name()
    activate()
    select()
    hide()
    very_hidden()
    set_first_sheet()
    protect()
    unprotect_range()
    set_selection()
    set_top_left_cell()
    set_row()
    set_row_pixels()
    set_default_row()
    set_column()
    set_column_pixels()
    outline_settings()
    freeze_panes()
    split_panes()
    merge_range()
    merge_range_type()
    set_zoom()
    right_to_left()
    hide_zero()
    set_background()
    set_tab_color()
    autofilter()
    filter_column()
    filter_column_list()
    set_vba_name()
    ignore_errors()
</pre> <h3>Cell notation</h3>
<p>Excel::Writer::XLSX supports two forms of notation to designate the position of cells: Row-column notation and A1 notation.</p>
<p>Row-column notation uses a zero based index for both row and column while A1 notation uses the standard Excel alphanumeric sequence of column letter and 1-based row. For example:</p>

<pre>    (0, 0)      # The top left cell in row-column notation.
    ('A1')      # The top left cell in A1 notation.
    (1999, 29)  # Row-column notation.
    ('AD2000')  # The same cell in A1 notation.
</pre>
<p>Row-column notation is useful if you are referring to cells programmatically:</p>

<pre>    for my $i ( 0 .. 9 ) {
        $worksheet-&gt;write( $i, 0, 'Hello' );    # Cells A1 to A10
    }
</pre>
<p>A1 notation is useful for setting up a worksheet manually and for working with formulas:</p>

<pre>    $worksheet-&gt;write( 'H1', 200 );
    $worksheet-&gt;write( 'H2', '=H1+1' );
</pre>
<p>In formulas and applicable methods you can also use the &quot;A:A&quot; column notation:</p>

<pre>    $worksheet-&gt;write( 'A1', '=SUM(B:B)' );
</pre>
<p>The &quot;Excel::Writer::XLSX::Utility&quot; module that is included in the distro contains helper functions for dealing with A1 notation, for example:</p>

<pre>    use Excel::Writer::XLSX::Utility;
    ( $row, $col ) = xl_cell_to_rowcol( 'C2' );    # (1, 2)
    $str           = xl_rowcol_to_cell( 1, 2 );    # C2
</pre>
<p>For simplicity, the parameter lists for the worksheet method calls in the following sections are given in terms of row-column notation. In all cases it is also possible to use A1 notation.</p>
<p>Note: in Excel it is also possible to use a R1C1 notation. This is not supported by Excel::Writer::XLSX.</p> <h3>write( $row, $column, $token, $format )</h3>
<p>Excel makes a distinction between data types such as strings, numbers, blanks, formulas and hyperlinks. To simplify the process of writing data the write() method acts as a general alias for several more specific methods:</p>

<pre>    write_string()
    write_number()
    write_blank()
    write_formula()
    write_url()
    write_row()
    write_col()
</pre>
<p>The general rule is that if the data looks like a <i>something</i> then a <i>something</i> is written. Here are some examples in both row-column and A1 notation:</p>

<pre>                                                        # Same as:
    $worksheet-&gt;write( 0, 0, 'Hello'                 ); # write_string()
    $worksheet-&gt;write( 1, 0, 'One'                   ); # write_string()
    $worksheet-&gt;write( 2, 0,  2                      ); # write_number()
    $worksheet-&gt;write( 3, 0,  3.00001                ); # write_number()
    $worksheet-&gt;write( 4, 0,  &quot;&quot;                     ); # write_blank()
    $worksheet-&gt;write( 5, 0,  ''                     ); # write_blank()
    $worksheet-&gt;write( 6, 0,  undef                  ); # write_blank()
    $worksheet-&gt;write( 7, 0                          ); # write_blank()
    $worksheet-&gt;write( 8, 0,  'http://www.perl.com/' ); # write_url()
    $worksheet-&gt;write( 'A9',  'ftp://ftp.cpan.org/'  ); # write_url()
    $worksheet-&gt;write( 'A10', 'internal:Sheet1!A1'   ); # write_url()
    $worksheet-&gt;write( 'A11', 'external:c:\foo.xlsx' ); # write_url()
    $worksheet-&gt;write( 'A12', '=A3 + 3*A4'           ); # write_formula()
    $worksheet-&gt;write( 'A13', '=SIN(PI()/4)'         ); # write_formula()
    $worksheet-&gt;write( 'A14', \@array                ); # write_row()
    $worksheet-&gt;write( 'A15', [\@array]              ); # write_col()
    # And if the keep_leading_zeros property is set:
    $worksheet-&gt;write( 'A16', '2'                    ); # write_number()
    $worksheet-&gt;write( 'A17', '02'                   ); # write_string()
    $worksheet-&gt;write( 'A18', '00002'                ); # write_string()
    # Write an array formula. Not available in Spreadsheet::WriteExcel.
    $worksheet-&gt;write( 'A19', '{=SUM(A1:B1*A2:B2)}'  ); # write_formula()
</pre>
<p>The &quot;looks like&quot; rule is defined by regular expressions:</p>
<p>write_number() if $token is a number based on the following regex: &quot;$token =~ /^([+-]?)(?=\d|\.\d)\d*(\.\d*)?([Ee]([+-]?\d+))?$/&quot;.</p>
<p>write_string() if keep_leading_zeros() is set and $token is an integer with leading zeros based on the following regex: &quot;$token =~ /^0\d+$/&quot;.</p>
<p>write_blank() if $token is undef or a blank string: &quot;undef&quot;, &quot;&quot; or ''.</p>
<p>write_url() if $token is a http, https, ftp or mailto URL based on the following regexes: &quot;$token =~ m|^[fh]tt?ps?://|&quot; or &quot;$token =~ m|^mailto:|&quot;.</p>
<p>write_url() if $token is an internal or external sheet reference based on the following regex: &quot;$token =~ m[^(in|ex)ternal:]&quot;.</p>
<p>write_formula() if the first character of $token is &quot;=&quot;.</p>
<p>write_array_formula() if the $token matches &quot;/^{=.*}$/&quot;.</p>
<p>write_row() if $token is an array ref.</p>
<p>write_col() if $token is an array ref of array refs.</p>
<p>write_string() if none of the previous conditions apply.</p>
<p>The $format parameter is optional. It should be a valid Format object, see &quot;CELL FORMATTING&quot;:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color( 'red' );
    $format-&gt;set_align( 'center' );
    $worksheet-&gt;write( 4, 0, 'Hello', $format );    # Formatted string
</pre>
<p>The <b>write()</b> method will ignore empty strings or &quot;undef&quot; tokens unless a format is also supplied. As such you needn't worry about special handling for empty or &quot;undef&quot; values in your data. See also the write_blank() method.</p>
<p>One problem with the write() method is that occasionally data looks like a number but you don't want it treated as a number. For example, zip codes or ID numbers often start with a leading zero. If you write this data as a number then the leading zero(s) will be stripped. You can change this default behaviour by using the keep_leading_zeros() method. While this property is in place any integers with leading zeros will be treated as strings and the zeros will be preserved. See the keep_leading_zeros() section for a full discussion of this issue.</p>
<p>You can also add your own data handlers to the write() method using add_write_handler().</p>
<p>The write() method will also handle Unicode strings in &quot;UTF-8&quot; format.</p>
<p>The &quot;write&quot; methods return:</p>

<pre>    0 for success.
   -1 for insufficient number of arguments.
   -2 for row or column out of bounds.
   -3 for string too long.
</pre> <h3>write_number( $row, $column, $number, $format )</h3>
<p>Write an integer or a float to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_number( 0, 0, 123456 );
    $worksheet-&gt;write_number( 'A2', 2.3451 );
</pre>
<p>See the note about &quot;Cell notation&quot;. The $format parameter is optional.</p>
<p>In general it is sufficient to use the write() method.</p>
<p><b>Note</b>: some versions of Excel 2007 do not display the calculated values of formulas written by Excel::Writer::XLSX. Applying all available Service Packs to Excel should fix this.</p> <h3>write_string( $row, $column, $string, $format )</h3>
<p>Write a string to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_string( 0, 0, 'Your text here' );
    $worksheet-&gt;write_string( 'A2', 'or here' );
</pre>
<p>The maximum string size is 32767 characters. However the maximum string segment that Excel can display in a cell is 1000. All 32767 characters can be displayed in the formula bar.</p>
<p>The $format parameter is optional.</p>
<p>The write() method will also handle strings in &quot;UTF-8&quot; format. See also the &quot;unicode_*.pl&quot; programs in the examples directory of the distro.</p>
<p>In general it is sufficient to use the write() method. However, you may sometimes wish to use the write_string() method to write data that looks like a number but that you don't want treated as a number. For example, zip codes or phone numbers:</p>

<pre>    # Write as a plain string
    $worksheet-&gt;write_string( 'A1', '01209' );
</pre>
<p>However, if the user edits this string Excel may convert it back to a number. To get around this you can use the Excel text format &quot;@&quot;:</p>

<pre>    # Format as a string. Doesn't change to a number when edited
    my $format1 = $workbook-&gt;add_format( num_format =&gt; '@' );
    $worksheet-&gt;write_string( 'A2', '01209', $format1 );
</pre>
<p>See also the note about &quot;Cell notation&quot;.</p> <h3>write_rich_string( $row, $column, $format, $string, ..., $cell_format )</h3>
<p>The write_rich_string() method is used to write strings with multiple formats. For example to write the string &quot;This is <b>bold</b> and this is <i>italic</i>&quot; you would use the following:</p>

<pre>    my $bold   = $workbook-&gt;add_format( bold   =&gt; 1 );
    my $italic = $workbook-&gt;add_format( italic =&gt; 1 );
    $worksheet-&gt;write_rich_string( 'A1',
        'This is ', $bold, 'bold', ' and this is ', $italic, 'italic' );
</pre>
<p>The basic rule is to break the string into fragments and put a $format object before the fragment that you want to format. For example:</p>

<pre>    # Unformatted string.
      'This is an example string'
    # Break it into fragments.
      'This is an ', 'example', ' string'
    # Add formatting before the fragments you want formatted.
      'This is an ', $format, 'example', ' string'
    # In Excel::Writer::XLSX.
    $worksheet-&gt;write_rich_string( 'A1',
        'This is an ', $format, 'example', ' string' );
</pre>
<p>String fragments that don't have a format are given a default format. So for example when writing the string &quot;Some <b>bold</b> text&quot; you would use the first example below but it would be equivalent to the second:</p>

<pre>    # With default formatting:
    my $bold    = $workbook-&gt;add_format( bold =&gt; 1 );
    $worksheet-&gt;write_rich_string( 'A1',
        'Some ', $bold, 'bold', ' text' );
    # Or more explicitly:
    my $bold    = $workbook-&gt;add_format( bold =&gt; 1 );
    my $default = $workbook-&gt;add_format();
    $worksheet-&gt;write_rich_string( 'A1',
        $default, 'Some ', $bold, 'bold', $default, ' text' );
</pre>
<p>As with Excel, only the font properties of the format such as font name, style, size, underline, color and effects are applied to the string fragments. Other features such as border, background, text wrap and alignment must be applied to the cell.</p>
<p>The write_rich_string() method allows you to do this by using the last argument as a cell format (if it is a format object). The following example centers a rich string in the cell:</p>

<pre>    my $bold   = $workbook-&gt;add_format( bold  =&gt; 1 );
    my $center = $workbook-&gt;add_format( align =&gt; 'center' );
    $worksheet-&gt;write_rich_string( 'A5',
        'Some ', $bold, 'bold text', ' centered', $center );
</pre>
<p>See the &quot;rich_strings.pl&quot; example in the distro for more examples.</p>

<pre>    my $bold   = $workbook-&gt;add_format( bold        =&gt; 1 );
    my $italic = $workbook-&gt;add_format( italic      =&gt; 1 );
    my $red    = $workbook-&gt;add_format( color       =&gt; 'red' );
    my $blue   = $workbook-&gt;add_format( color       =&gt; 'blue' );
    my $center = $workbook-&gt;add_format( align       =&gt; 'center' );
    my $super  = $workbook-&gt;add_format( font_script =&gt; 1 );
    # Write some strings with multiple formats.
    $worksheet-&gt;write_rich_string( 'A1',
        'This is ', $bold, 'bold', ' and this is ', $italic, 'italic' );
    $worksheet-&gt;write_rich_string( 'A3',
        'This is ', $red, 'red', ' and this is ', $blue, 'blue' );
    $worksheet-&gt;write_rich_string( 'A5',
        'Some ', $bold, 'bold text', ' centered', $center );
    $worksheet-&gt;write_rich_string( 'A7',
        $italic, 'j = k', $super, '(n-1)', $center );
</pre>
<p>As with write_sting() the maximum string size is 32767 characters. See also the note about &quot;Cell notation&quot;.</p> <h3><b>keep_leading_zeros()</b></h3>
<p>This method changes the default handling of integers with leading zeros when using the write() method.</p>
<p>The write() method uses regular expressions to determine what type of data to write to an Excel worksheet. If the data looks like a number it writes a number using write_number(). One problem with this approach is that occasionally data looks like a number but you don't want it treated as a number.</p>
<p>Zip codes and ID numbers, for example, often start with a leading zero. If you write this data as a number then the leading zero(s) will be stripped. This is the also the default behaviour when you enter data manually in Excel.</p>
<p>To get around this you can use one of three options. Write a formatted number, write the number as a string or use the keep_leading_zeros() method to change the default behaviour of write():</p>

<pre>    # Implicitly write a number, the leading zero is removed: 1209
    $worksheet-&gt;write( 'A1', '01209' );
    # Write a zero padded number using a format: 01209
    my $format1 = $workbook-&gt;add_format( num_format =&gt; '00000' );
    $worksheet-&gt;write( 'A2', '01209', $format1 );
    # Write explicitly as a string: 01209
    $worksheet-&gt;write_string( 'A3', '01209' );
    # Write implicitly as a string: 01209
    $worksheet-&gt;keep_leading_zeros();
    $worksheet-&gt;write( 'A4', '01209' );
</pre>
<p>The above code would generate a worksheet that looked like the following:</p>

<pre>     -----------------------------------------------------------
    |   |     A     |     B     |     C     |     D     | ...
     -----------------------------------------------------------
    | 1 |      1209 |           |           |           | ...
    | 2 |     01209 |           |           |           | ...
    | 3 | 01209     |           |           |           | ...
    | 4 | 01209     |           |           |           | ...
</pre>
<p>The examples are on different sides of the cells due to the fact that Excel displays strings with a left justification and numbers with a right justification by default. You can change this by using a format to justify the data, see &quot;CELL FORMATTING&quot;.</p>
<p>It should be noted that if the user edits the data in examples &quot;A3&quot; and &quot;A4&quot; the strings will revert back to numbers. Again this is Excel's default behaviour. To avoid this you can use the text format &quot;@&quot;:</p>

<pre>    # Format as a string (01209)
    my $format2 = $workbook-&gt;add_format( num_format =&gt; '@' );
    $worksheet-&gt;write_string( 'A5', '01209', $format2 );
</pre>
<p>The keep_leading_zeros() property is off by default. The keep_leading_zeros() method takes 0 or 1 as an argument. It defaults to 1 if an argument isn't specified:</p>

<pre>    $worksheet-&gt;keep_leading_zeros();       # Set on
    $worksheet-&gt;keep_leading_zeros( 1 );    # Set on
    $worksheet-&gt;keep_leading_zeros( 0 );    # Set off
</pre>
<p>See also the add_write_handler() method.</p> <h3>write_blank( $row, $column, $format )</h3>
<p>Write a blank cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_blank( 0, 0, $format );
</pre>
<p>This method is used to add formatting to a cell which doesn't contain a string or number value.</p>
<p>Excel differentiates between an &quot;Empty&quot; cell and a &quot;Blank&quot; cell. An &quot;Empty&quot; cell is a cell which doesn't contain data whilst a &quot;Blank&quot; cell is a cell which doesn't contain data but does contain formatting. Excel stores &quot;Blank&quot; cells but ignores &quot;Empty&quot; cells.</p>
<p>As such, if you write an empty cell without formatting it is ignored:</p>

<pre>    $worksheet-&gt;write( 'A1', undef, $format );    # write_blank()
    $worksheet-&gt;write( 'A2', undef );             # Ignored
</pre>
<p>This seemingly uninteresting fact means that you can write arrays of data without special treatment for &quot;undef&quot; or empty string values.</p>
<p>See the note about &quot;Cell notation&quot;.</p> <h3>write_row( $row, $column, $array_ref, $format )</h3>
<p>The write_row() method can be used to write a 1D or 2D array of data in one go. This is useful for converting the results of a database query into an Excel worksheet. You must pass a reference to the array of data rather than the array itself. The write() method is then called for each element of the data. For example:</p>

<pre>    @array = ( 'awk', 'gawk', 'mawk' );
    $array_ref = \@array;
    $worksheet-&gt;write_row( 0, 0, $array_ref );
    # The above example is equivalent to:
    $worksheet-&gt;write( 0, 0, $array[0] );
    $worksheet-&gt;write( 0, 1, $array[1] );
    $worksheet-&gt;write( 0, 2, $array[2] );
</pre>
<p>Note: For convenience the write() method behaves in the same way as write_row() if it is passed an array reference. Therefore the following two method calls are equivalent:</p>

<pre>    $worksheet-&gt;write_row( 'A1', $array_ref );    # Write a row of data
    $worksheet-&gt;write(     'A1', $array_ref );    # Same thing
</pre>
<p>As with all of the write methods the $format parameter is optional. If a format is specified it is applied to all the elements of the data array.</p>
<p>Array references within the data will be treated as columns. This allows you to write 2D arrays of data in one go. For example:</p>

<pre>    @eec =  (
                ['maggie', 'milly', 'molly', 'may'  ],
                [13,       14,      15,      16     ],
                ['shell',  'star',  'crab',  'stone']
            );
    $worksheet-&gt;write_row( 'A1', \@eec );
</pre>
<p>Would produce a worksheet as follows:</p>

<pre>     -----------------------------------------------------------
    |   |    A    |    B    |    C    |    D    |    E    | ...
     -----------------------------------------------------------
    | 1 | maggie  | 13      | shell   | ...     |  ...    | ...
    | 2 | milly   | 14      | star    | ...     |  ...    | ...
    | 3 | molly   | 15      | crab    | ...     |  ...    | ...
    | 4 | may     | 16      | stone   | ...     |  ...    | ...
    | 5 | ...     | ...     | ...     | ...     |  ...    | ...
    | 6 | ...     | ...     | ...     | ...     |  ...    | ...
</pre>
<p>To write the data in a row-column order refer to the write_col() method below.</p>
<p>Any &quot;undef&quot; values in the data will be ignored unless a format is applied to the data, in which case a formatted blank cell will be written. In either case the appropriate row or column value will still be incremented.</p>
<p>To find out more about array references refer to &quot;perlref&quot; and &quot;perlreftut&quot; in the main Perl documentation. To find out more about 2D arrays or &quot;lists of lists&quot; refer to &quot;perllol&quot;.</p>
<p>The write_row() method returns the first error encountered when writing the elements of the data or zero if no errors were encountered. See the return values described for the write() method above.</p>
<p>The write_row() method allows the following idiomatic conversion of a text file to an Excel file:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'file.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    open INPUT, 'file.txt' or die &quot;Couldn't open file: $!&quot;;
    $worksheet-&gt;write( $. -1, 0, [split] ) while &lt;INPUT&gt;;
    $workbook-&gt;close();
</pre> <h3>write_col( $row, $column, $array_ref, $format )</h3>
<p>The write_col() method can be used to write a 1D or 2D array of data in one go. This is useful for converting the results of a database query into an Excel worksheet. You must pass a reference to the array of data rather than the array itself. The write() method is then called for each element of the data. For example:</p>

<pre>    @array = ( 'awk', 'gawk', 'mawk' );
    $array_ref = \@array;
    $worksheet-&gt;write_col( 0, 0, $array_ref );
    # The above example is equivalent to:
    $worksheet-&gt;write( 0, 0, $array[0] );
    $worksheet-&gt;write( 1, 0, $array[1] );
    $worksheet-&gt;write( 2, 0, $array[2] );
</pre>
<p>As with all of the write methods the $format parameter is optional. If a format is specified it is applied to all the elements of the data array.</p>
<p>Array references within the data will be treated as rows. This allows you to write 2D arrays of data in one go. For example:</p>

<pre>    @eec =  (
                ['maggie', 'milly', 'molly', 'may'  ],
                [13,       14,      15,      16     ],
                ['shell',  'star',  'crab',  'stone']
            );
    $worksheet-&gt;write_col( 'A1', \@eec );
</pre>
<p>Would produce a worksheet as follows:</p>

<pre>     -----------------------------------------------------------
    |   |    A    |    B    |    C    |    D    |    E    | ...
     -----------------------------------------------------------
    | 1 | maggie  | milly   | molly   | may     |  ...    | ...
    | 2 | 13      | 14      | 15      | 16      |  ...    | ...
    | 3 | shell   | star    | crab    | stone   |  ...    | ...
    | 4 | ...     | ...     | ...     | ...     |  ...    | ...
    | 5 | ...     | ...     | ...     | ...     |  ...    | ...
    | 6 | ...     | ...     | ...     | ...     |  ...    | ...
</pre>
<p>To write the data in a column-row order refer to the write_row() method above.</p>
<p>Any &quot;undef&quot; values in the data will be ignored unless a format is applied to the data, in which case a formatted blank cell will be written. In either case the appropriate row or column value will still be incremented.</p>
<p>As noted above the write() method can be used as a synonym for write_row() and write_row() handles nested array refs as columns. Therefore, the following two method calls are equivalent although the more explicit call to write_col() would be preferable for maintainability:</p>

<pre>    $worksheet-&gt;write_col( 'A1', $array_ref     ); # Write a column of data
    $worksheet-&gt;write(     'A1', [ $array_ref ] ); # Same thing
</pre>
<p>To find out more about array references refer to &quot;perlref&quot; and &quot;perlreftut&quot; in the main Perl documentation. To find out more about 2D arrays or &quot;lists of lists&quot; refer to &quot;perllol&quot;.</p>
<p>The write_col() method returns the first error encountered when writing the elements of the data or zero if no errors were encountered. See the return values described for the write() method above.</p> <h3>write_date_time( $row, $col, $date_string, $format )</h3>
<p>The write_date_time() method can be used to write a date or time to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_date_time( 'A1', '2004-05-13T23:20', $date_format );
</pre>
<p>The $date_string should be in the following format:</p>

<pre>    yyyy-mm-ddThh:mm:ss.sss
</pre>
<p>This conforms to an ISO8601 date but it should be noted that the full range of ISO8601 formats are not supported.</p>
<p>The following variations on the $date_string parameter are permitted:</p>

<pre>    yyyy-mm-ddThh:mm:ss.sss         # Standard format
    yyyy-mm-ddT                     # No time
              Thh:mm:ss.sss         # No date
    yyyy-mm-ddThh:mm:ss.sssZ        # Additional Z (but not time zones)
    yyyy-mm-ddThh:mm:ss             # No fractional seconds
    yyyy-mm-ddThh:mm                # No seconds
</pre>
<p>Note that the &quot;T&quot; is required in all cases.</p>
<p>A date should always have a $format, otherwise it will appear as a number, see &quot;DATES AND TIME IN EXCEL&quot; and &quot;CELL FORMATTING&quot;. Here is a typical example:</p>

<pre>    my $date_format = $workbook-&gt;add_format( num_format =&gt; 'mm/dd/yy' );
    $worksheet-&gt;write_date_time( 'A1', '2004-05-13T23:20', $date_format );
</pre>
<p>Valid dates should be in the range 1900-01-01 to 9999-12-31, for the 1900 epoch and 1904-01-01 to 9999-12-31, for the 1904 epoch. As with Excel, dates outside these ranges will be written as a string.</p>
<p>See also the date_time.pl program in the &quot;examples&quot; directory of the distro.</p> <h3>write_url( $row, $col, $url, $format, $label )</h3>
<p>Write a hyperlink to a URL in the cell specified by $row and $column. The hyperlink is comprised of two elements: the visible label and the invisible link. The visible label is the same as the link unless an alternative label is specified. The $label parameter is optional. The label is written using the write() method. Therefore it is possible to write strings, numbers or formulas as labels.</p>
<p>The $format parameter is also optional and the default Excel hyperlink style will be used if it isn't specified. If required you can access the default url format using the Workbook &quot;get_default_url_format&quot; method:</p>

<pre>    my $url_format = $workbook-&gt;get_default_url_format();
</pre>
<p>There are four web style URI's supported: &quot;http://&quot;, &quot;https://&quot;, &quot;ftp://&quot; and &quot;mailto:&quot;:</p>

<pre>    $worksheet-&gt;write_url( 0, 0, 'ftp://www.perl.org/' );
    $worksheet-&gt;write_url( 'A3', 'http://www.perl.com/' );
    $worksheet-&gt;write_url( 'A4', 'mailto:jmcnamara@cpan.org' );
</pre>
<p>You can display an alternative string using the $label parameter:</p>

<pre>    $worksheet-&gt;write_url( 1, 0, 'http://www.perl.com/', undef, 'Perl' );
</pre>
<p>If you wish to have some other cell data such as a number or a formula you can overwrite the cell using another call to &quot;write_*()&quot;:</p>

<pre>    $worksheet-&gt;write_url( 'A1', 'http://www.perl.com/' );
    # Overwrite the URL string with a formula. The cell is still a link.
    # Note the use of the default url format for consistency with other links.
    my $url_format = $workbook-&gt;get_default_url_format();
    $worksheet-&gt;write_formula( 'A1', '=1+1', $url_format );
</pre>
<p>There are two local URIs supported: &quot;internal:&quot; and &quot;external:&quot;. These are used for hyperlinks to internal worksheet references or external workbook and worksheet references:</p>

<pre>    $worksheet-&gt;write_url( 'A6',  'internal:Sheet2!A1' );
    $worksheet-&gt;write_url( 'A7',  'internal:Sheet2!A1' );
    $worksheet-&gt;write_url( 'A8',  'internal:Sheet2!A1:B2' );
    $worksheet-&gt;write_url( 'A9',  q{internal:'Sales Data'!A1} );
    $worksheet-&gt;write_url( 'A10', 'external:c:\temp\foo.xlsx' );
    $worksheet-&gt;write_url( 'A11', 'external:c:\foo.xlsx#Sheet2!A1' );
    $worksheet-&gt;write_url( 'A12', 'external:..\foo.xlsx' );
    $worksheet-&gt;write_url( 'A13', 'external:..\foo.xlsx#Sheet2!A1' );
    $worksheet-&gt;write_url( 'A13', 'external:\\\\NET\share\foo.xlsx' );
</pre>
<p>All of the these URI types are recognised by the write() method, see above.</p>
<p>Worksheet references are typically of the form &quot;Sheet1!A1&quot;. You can also refer to a worksheet range using the standard Excel notation: &quot;Sheet1!A1:B2&quot;.</p>
<p>In external links the workbook and worksheet name must be separated by the &quot;#&quot; character: &quot;external:Workbook.xlsx#Sheet1!A1'&quot;.</p>
<p>You can also link to a named range in the target worksheet. For example say you have a named range called &quot;my_name&quot; in the workbook &quot;c:\temp\foo.xlsx&quot; you could link to it as follows:</p>

<pre>    $worksheet-&gt;write_url( 'A14', 'external:c:\temp\foo.xlsx#my_name' );
</pre>
<p>Excel requires that worksheet names containing spaces or non alphanumeric characters are single quoted as follows &quot;'Sales Data'!A1&quot;. If you need to do this in a single quoted string then you can either escape the single quotes &quot;\'&quot; or use the quote operator &quot;q{}&quot; as described in &quot;perlop&quot; in the main Perl documentation.</p>
<p>Links to network files are also supported. MS/Novell Network files normally begin with two back slashes as follows &quot;\\NETWORK\etc&quot;. In order to generate this in a single or double quoted string you will have to escape the backslashes, '\\\\NETWORK\etc'.</p>
<p>If you are using double quote strings then you should be careful to escape anything that looks like a metacharacter. For more information see &quot;perlfaq5: Why can't I use &quot;C:\temp\foo&quot; in DOS paths?&quot;.</p>
<p>Finally, you can avoid most of these quoting problems by using forward slashes. These are translated internally to backslashes:</p>

<pre>    $worksheet-&gt;write_url( 'A14', &quot;external:c:/temp/foo.xlsx&quot; );
    $worksheet-&gt;write_url( 'A15', 'external://NETWORK/share/foo.xlsx' );
</pre>
<p>Note: Excel::Writer::XLSX will escape the following characters in URLs as required by Excel: &quot;\s &quot; &lt; &gt; \ [ ] ` ^ { }&quot; unless the URL already contains %xx style escapes. In which case it is assumed that the URL was escaped correctly by the user and will by passed directly to Excel.</p>
<p>Versions of Excel prior to Excel 2015 limited hyperlink links and anchor/locations to 255 characters each. Versions after that support urls up to 2079 characters. Excel::Writer::XLSX versions &gt;= 1.0.2 support the new longer limit by default.</p>
<p>See also, the note about &quot;Cell notation&quot;.</p> <h3>write_formula( $row, $column, $formula, $format, $value )</h3>
<p>Write a formula or function to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_formula( 0, 0, '=$B$3 + B4' );
    $worksheet-&gt;write_formula( 1, 0, '=SIN(PI()/4)' );
    $worksheet-&gt;write_formula( 2, 0, '=SUM(B1:B5)' );
    $worksheet-&gt;write_formula( 'A4', '=IF(A3&gt;1,&quot;Yes&quot;, &quot;No&quot;)' );
    $worksheet-&gt;write_formula( 'A5', '=AVERAGE(1, 2, 3, 4)' );
    $worksheet-&gt;write_formula( 'A6', '=DATEVALUE(&quot;1-Jan-2001&quot;)' );
</pre>
<p>Array formulas are also supported:</p>

<pre>    $worksheet-&gt;write_formula( 'A7', '{=SUM(A1:B1*A2:B2)}' );
</pre>
<p>See also the write_array_formula() method below.</p>
<p>See the note about &quot;Cell notation&quot;. For more information about writing Excel formulas see &quot;FORMULAS AND FUNCTIONS IN EXCEL&quot;</p>
<p>If required, it is also possible to specify the calculated value of the formula. This is occasionally necessary when working with non-Excel applications that don't calculate the value of the formula. The calculated $value is added at the end of the argument list:</p>

<pre>    $worksheet-&gt;write( 'A1', '=2+2', $format, 4 );
</pre>
<p>However, this probably isn't something that you will ever need to do. If you do use this feature then do so with care.</p> <h3>write_array_formula($first_row, $first_col, $last_row, $last_col, $formula, $format, $value)</h3>
<p>Write an array formula to a cell range. In Excel an array formula is a formula that performs a calculation on a set of values. It can return a single value or a range of values.</p>
<p>An array formula is indicated by a pair of braces around the formula: &quot;{=SUM(A1:B1*A2:B2)}&quot;. If the array formula returns a single value then the $first_ and $last_ parameters should be the same:</p>

<pre>    $worksheet-&gt;write_array_formula('A1:A1', '{=SUM(B1:C1*B2:C2)}');
</pre>
<p>It this case however it is easier to just use the write_formula() or write() methods:</p>

<pre>    # Same as above but more concise.
    $worksheet-&gt;write( 'A1', '{=SUM(B1:C1*B2:C2)}' );
    $worksheet-&gt;write_formula( 'A1', '{=SUM(B1:C1*B2:C2)}' );
</pre>
<p>For array formulas that return a range of values you must specify the range that the return values will be written to:</p>

<pre>    $worksheet-&gt;write_array_formula( 'A1:A3',    '{=TREND(C1:C3,B1:B3)}' );
    $worksheet-&gt;write_array_formula( 0, 0, 2, 0, '{=TREND(C1:C3,B1:B3)}' );
</pre>
<p>If required, it is also possible to specify the calculated value of the formula. This is occasionally necessary when working with non-Excel applications that don't calculate the value of the formula. However, using this parameter only writes a single value to the upper left cell in the result array. For a multi-cell array formula where the results are required, the other result values can be specified by using write_number() to write to the appropriate cell:</p>

<pre>    # Specify the result for a single cell range.
    $worksheet-&gt;write_array_formula( 'A1:A3', '{=SUM(B1:C1*B2:C2)}, $format, 2005 );
    # Specify the results for a multi cell range.
    $worksheet-&gt;write_array_formula( 'A1:A3', '{=TREND(C1:C3,B1:B3)}', $format, 105 );
    $worksheet-&gt;write_number( 'A2', 12, format );
    $worksheet-&gt;write_number( 'A3', 14, format );
</pre>
<p>In addition, some early versions of Excel 2007 don't calculate the values of array formulas when they aren't supplied. Installing the latest Office Service Pack should fix this issue.</p>
<p>See also the &quot;array_formula.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>Note: Array formulas are not supported by Spreadsheet::WriteExcel.</p> <h3>write_boolean( $row, $column, $value, $format )</h3>
<p>Write an Excel boolean value to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_boolean( 'A1', 1          );  # TRUE
    $worksheet-&gt;write_boolean( 'A2', 0          );  # FALSE
    $worksheet-&gt;write_boolean( 'A3', undef      );  # FALSE
    $worksheet-&gt;write_boolean( 'A3', 0, $format );  # FALSE, with format.
</pre>
<p>A $value that is true or false using Perl's rules will be written as an Excel boolean &quot;TRUE&quot; or &quot;FALSE&quot; value.</p>
<p>See the note about &quot;Cell notation&quot;.</p> <h3>store_formula( $formula )</h3>
<p>Deprecated. This is a Spreadsheet::WriteExcel method that is no longer required by Excel::Writer::XLSX. See below.</p> <h3>repeat_formula( $row, $col, $formula, $format )</h3>
<p>Deprecated. This is a Spreadsheet::WriteExcel method that is no longer required by Excel::Writer::XLSX.</p>
<p>In Spreadsheet::WriteExcel it was computationally expensive to write formulas since they were parsed by a recursive descent parser. The store_formula() and repeat_formula() methods were used as a way of avoiding the overhead of repeated formulas by reusing a pre-parsed formula.</p>
<p>In Excel::Writer::XLSX this is no longer necessary since it is just as quick to write a formula as it is to write a string or a number.</p>
<p>The methods remain for backward compatibility but new Excel::Writer::XLSX programs shouldn't use them.</p> <h3>write_comment( $row, $column, $string, ... )</h3>
<p>The write_comment() method is used to add a comment to a cell. A cell comment is indicated in Excel by a small red triangle in the upper right-hand corner of the cell. Moving the cursor over the red triangle will reveal the comment.</p>
<p>The following example shows how to add a comment to a cell:</p>

<pre>    $worksheet-&gt;write        ( 2, 2, 'Hello' );
    $worksheet-&gt;write_comment( 2, 2, 'This is a comment.' );
</pre>
<p>As usual you can replace the $row and $column parameters with an &quot;A1&quot; cell reference. See the note about &quot;Cell notation&quot;.</p>

<pre>    $worksheet-&gt;write        ( 'C3', 'Hello');
    $worksheet-&gt;write_comment( 'C3', 'This is a comment.' );
</pre>
<p>The write_comment() method will also handle strings in &quot;UTF-8&quot; format.</p>

<pre>    $worksheet-&gt;write_comment( 'C3', &quot;\x{263a}&quot; );       # Smiley
    $worksheet-&gt;write_comment( 'C4', 'Comment ca va?' );
</pre>
<p>In addition to the basic 3 argument form of write_comment() you can pass in several optional key/value pairs to control the format of the comment. For example:</p>

<pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', visible =&gt; 1, author =&gt; 'Perl' );
</pre>
<p>Most of these options are quite specific and in general the default comment behaves will be all that you need. However, should you need greater control over the format of the cell comment the following options are available:</p>

<pre>    author
    visible
    x_scale
    width
    y_scale
    height
    color
    start_cell
    start_row
    start_col
    x_offset
    y_offset
    font
    font_size
</pre>
<dl> 
<dt>Option: author</dt> 
<dd>This option is used to indicate who is the author of the cell comment. Excel displays the author of the comment in the status bar at the bottom of the worksheet. This is usually of interest in corporate environments where several people might review and provide comments to a workbook.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Atonement', author =&gt; 'Ian McEwan' );
    </pre> <p>The default author for all cell comments can be set using the set_comments_author() method (see below).</p>  <pre>    $worksheet-&gt;set_comments_author( 'Perl' );
    </pre> </dd> 
<dt>Option: visible</dt> 
<dd>This option is used to make a cell comment visible when the worksheet is opened. The default behaviour in Excel is that comments are initially hidden. However, it is also possible in Excel to make individual or all comments visible. In Excel::Writer::XLSX individual comments can be made visible as follows:  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', visible =&gt; 1 );
    </pre> <p>It is possible to make all comments in a worksheet visible using the show_comments() worksheet method (see below). Alternatively, if all of the cell comments have been made visible you can hide individual comments:</p>  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', visible =&gt; 0 );
    </pre> </dd> 
<dt>Option: x_scale</dt> 
<dd>This option is used to set the width of the cell comment box as a factor of the default width.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', x_scale =&gt; 2 );
    $worksheet-&gt;write_comment( 'C4', 'Hello', x_scale =&gt; 4.2 );
    </pre> </dd> 
<dt>Option: width</dt> 
<dd>This option is used to set the width of the cell comment box explicitly in pixels.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', width =&gt; 200 );
    </pre> </dd> 
<dt>Option: y_scale</dt> 
<dd>This option is used to set the height of the cell comment box as a factor of the default height.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', y_scale =&gt; 2 );
    $worksheet-&gt;write_comment( 'C4', 'Hello', y_scale =&gt; 4.2 );
    </pre> </dd> 
<dt>Option: height</dt> 
<dd>This option is used to set the height of the cell comment box explicitly in pixels.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', height =&gt; 200 );
    </pre> </dd> 
<dt>Option: color</dt> 
<dd>This option is used to set the background colour of cell comment box. You can use one of the named colours recognised by Excel::Writer::XLSX or a Html style &quot;#RRGGBB&quot; colour. See &quot;WORKING WITH COLOURS&quot;.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', color =&gt; 'green' );
    $worksheet-&gt;write_comment( 'C4', 'Hello', color =&gt; '#FF6600' ); # Orange
    </pre> </dd> 
<dt>Option: start_cell</dt> 
<dd>This option is used to set the cell in which the comment will appear. By default Excel displays comments one cell to the right and one cell above the cell to which the comment relates. However, you can change this behaviour if you wish. In the following example the comment which would appear by default in cell &quot;D2&quot; is moved to &quot;E2&quot;.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', start_cell =&gt; 'E2' );
    </pre> </dd> 
<dt>Option: start_row</dt> 
<dd>This option is used to set the row in which the comment will appear. See the &quot;start_cell&quot; option above. The row is zero indexed.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', start_row =&gt; 0 );
    </pre> </dd> 
<dt>Option: start_col</dt> 
<dd>This option is used to set the column in which the comment will appear. See the &quot;start_cell&quot; option above. The column is zero indexed.  <pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', start_col =&gt; 4 );
    </pre> </dd> 
<dt>Option: x_offset</dt> 
<dd>This option is used to change the x offset, in pixels, of a comment within a cell:  <pre>    $worksheet-&gt;write_comment( 'C3', $comment, x_offset =&gt; 30 );
    </pre> </dd> 
<dt>Option: y_offset</dt> 
<dd>This option is used to change the y offset, in pixels, of a comment within a cell:  <pre>    $worksheet-&gt;write_comment('C3', $comment, y_offset =&gt; 30);
    </pre> </dd> 
<dt>Option: font</dt> 
<dd>This option is used to change the font used in the comment from 'Tahoma' which is the default.  <pre>    $worksheet-&gt;write_comment('C3', $comment, font =&gt; 'Calibri');
    </pre> </dd> 
<dt>Option: font_size</dt> 
<dd>This option is used to change the font size used in the comment from 8 which is the default.  <pre>    $worksheet-&gt;write_comment('C3', $comment, font_size =&gt; 20);
    </pre> </dd>
</dl>
<p>You can apply as many of these options as you require.</p>
<p><b>Note about using options that adjust the position of the cell comment such as start_cell, start_row, start_col, x_offset and y_offset</b>: Excel only displays offset cell comments when they are displayed as &quot;visible&quot;. Excel does <b>not</b> display hidden cells as moved when you mouse over them.</p>
<p><b>Note about row height and comments</b>. If you specify the height of a row that contains a comment then Excel::Writer::XLSX will adjust the height of the comment to maintain the default or user specified dimensions. However, the height of a row can also be adjusted automatically by Excel if the text wrap property is set or large fonts are used in the cell. This means that the height of the row is unknown to the module at run time and thus the comment box is stretched with the row. Use the set_row() method to specify the row height explicitly and avoid this problem.</p> <h3><b>show_comments()</b></h3>
<p>This method is used to make all cell comments visible when a worksheet is opened.</p>

<pre>    $worksheet-&gt;show_comments();
</pre>
<p>Individual comments can be made visible using the &quot;visible&quot; parameter of the &quot;write_comment&quot; method (see above):</p>

<pre>    $worksheet-&gt;write_comment( 'C3', 'Hello', visible =&gt; 1 );
</pre>
<p>If all of the cell comments have been made visible you can hide individual comments as follows:</p>

<pre>    $worksheet-&gt;show_comments();
    $worksheet-&gt;write_comment( 'C3', 'Hello', visible =&gt; 0 );
</pre> <h3><b>set_comments_author()</b></h3>
<p>This method is used to set the default author of all cell comments.</p>

<pre>    $worksheet-&gt;set_comments_author( 'Perl' );
</pre>
<p>Individual comment authors can be set using the &quot;author&quot; parameter of the &quot;write_comment&quot; method (see above).</p>
<p>The default comment author is an empty string, '', if no author is specified.</p> <h3>add_write_handler( $re, $code_ref )</h3>
<p>This method is used to extend the Excel::Writer::XLSX <b>write()</b> method to handle user defined data.</p>
<p>If you refer to the section on write() above you will see that it acts as an alias for several more specific &quot;write_*&quot; methods. However, it doesn't always act in exactly the way that you would like it to.</p>
<p>One solution is to filter the input data yourself and call the appropriate &quot;write_*&quot; method. Another approach is to use the add_write_handler() method to add your own automated behaviour to write().</p>
<p>The add_write_handler() method take two arguments, $re, a regular expression to match incoming data and $code_ref a callback function to handle the matched data:</p>

<pre>    $worksheet-&gt;add_write_handler( qr/^\d\d\d\d$/, \&amp;my_write );
</pre>
<p>(In the these examples the &quot;qr&quot; operator is used to quote the regular expression strings, see perlop for more details).</p>
<p>The method is used as follows. say you wished to write 7 digit ID numbers as a string so that any leading zeros were preserved*, you could do something like the following:</p>

<pre>    $worksheet-&gt;add_write_handler( qr/^\d{7}$/, \&amp;write_my_id );
    sub write_my_id {
        my $worksheet = shift;
        return $worksheet-&gt;write_string( @_ );
    }
</pre>
<p>* You could also use the keep_leading_zeros() method for this.</p>
<p>Then if you call write() with an appropriate string it will be handled automatically:</p>

<pre>    # Writes 0000000. It would normally be written as a number; 0.
    $worksheet-&gt;write( 'A1', '0000000' );
</pre>
<p>The callback function will receive a reference to the calling worksheet and all of the other arguments that were passed to write(). The callback will see an @_ argument list that looks like the following:</p>

<pre>    $_[0]   A ref to the calling worksheet. *
    $_[1]   Zero based row number.
    $_[2]   Zero based column number.
    $_[3]   A number or string or token.
    $_[4]   A format ref if any.
    $_[5]   Any other arguments.
    ...
    *  It is good style to shift this off the list so the @_ is the same
       as the argument list seen by write().
</pre>
<p>Your callback should return() the return value of the &quot;write_*&quot; method that was called or &quot;undef&quot; to indicate that you rejected the match and want write() to continue as normal.</p>
<p>So for example if you wished to apply the previous filter only to ID values that occur in the first column you could modify your callback function as follows:</p>

<pre>    sub write_my_id {
        my $worksheet = shift;
        my $col       = $_[1];
        if ( $col == 0 ) {
            return $worksheet-&gt;write_string( @_ );
        }
        else {
            # Reject the match and return control to write()
            return undef;
        }
    }
</pre>
<p>Now, you will get different behaviour for the first column and other columns:</p>

<pre>    $worksheet-&gt;write( 'A1', '0000000' );    # Writes 0000000
    $worksheet-&gt;write( 'B1', '0000000' );    # Writes 0
</pre>
<p>You may add more than one handler in which case they will be called in the order that they were added.</p>
<p>Note, the add_write_handler() method is particularly suited for handling dates.</p>
<p>See the &quot;write_handler 1-4&quot; programs in the &quot;examples&quot; directory for further examples.</p> <h3>insert_image( $row, $col, $filename, { %options } )</h3>
<p>This method can be used to insert a image into a worksheet. The image can be in PNG, JPEG, GIF or BMP format.</p>

<pre>    $worksheet1-&gt;insert_image( 'A1', 'perl.bmp' );
    $worksheet2-&gt;insert_image( 'A1', '../images/perl.bmp' );
    $worksheet3-&gt;insert_image( 'A1', '.c:\images\perl.bmp' );
</pre>
<p>This is the equivalent of Excel's menu option to insert an image using the option to &quot;Place over Cells&quot;. See embed_image() below for the equivalent method to &quot;Place in Cell&quot;.</p>
<p>The optional &quot;options&quot; hash/hashref parameter can be used to set various options for the image. The defaults are:</p>

<pre>    %options = (
        x_offset        =&gt; 0,
        y_offset        =&gt; 0,
        x_scale         =&gt; 1,
        y_scale         =&gt; 1,
        object_position =&gt; 2,
        url             =&gt; undef,
        tip             =&gt; undef,
        description     =&gt; $filename,
        decorative      =&gt; 0,
    );
</pre>
<p>The parameters &quot;x_offset&quot; and &quot;y_offset&quot; can be used to specify an offset from the top left hand corner of the cell specified by $row and $col. The offset values are in pixels.</p>

<pre>    $worksheet1-&gt;insert_image('A1', 'perl.bmp', { x_offset =&gt;32, y_offset =&gt; 10 });
</pre>
<p>The offsets can be greater than the width or height of the underlying cell. This can be occasionally useful if you wish to align two or more images relative to the same cell.</p>
<p>The parameters &quot;x_scale&quot; and &quot;y_scale&quot; can be used to scale the inserted image horizontally and vertically:</p>

<pre>    # Scale the inserted image: width x 2.0, height x 0.8
    $worksheet-&gt;insert_image( 'A1', 'perl.bmp', { y_scale =&gt; 2, y_scale =&gt; 0.8 } );
</pre>
<p>The positioning of the image when cells are resized can be set with the &quot;object_position&quot; parameter:</p>

<pre>    $worksheet-&gt;insert_image( 'A1', 'perl.bmp', { object_position =&gt; 1 } );
</pre>
<p>The &quot;object_position&quot; parameter can have one of the following allowable values:</p>

<pre>    1. Move and size with cells.
    2. Move but don't size with cells.
    3. Don't move or size with cells.
    4. Same as Option 1, see below.
</pre>
<p>Option 4 appears in Excel as Option 1. However, the worksheet object is sized to take hidden rows or columns into account. This allows the user to hide an image in a cell, possibly as part of an autofilter.</p>
<p>The &quot;url&quot; option can be use to used to add a hyperlink to an image:</p>

<pre>    $worksheet-&gt;insert_image( 'A1', 'logo.png',
        { url =&gt; 'https://github.com/jmcnamara' } );
</pre>
<p>The supported url formats are the same as those supported by the write_url() method and the same rules/limits apply.</p>
<p>The &quot;tip&quot; option can be use to used to add a mouseover tip to the hyperlink:</p>

<pre>    $worksheet-&gt;insert_image( 'A1', 'logo.png',
        {
            url =&gt; 'https://github.com/jmcnamara',
            tip =&gt; 'GitHub'
        }
    );
</pre>
<p>The &quot;description&quot; parameter can be used to specify a description or &quot;alt text&quot; string for the image. In general this would be used to provide a text description of the image to help accessibility. It is an optional parameter and defaults to the filename of the image. It can be used as follows:</p>

<pre>    $worksheet-&gt;insert_image( 'E9', 'logo.png',
                              {description =&gt; &quot;This is some alternative text&quot;} );
</pre>
<p>The optional &quot;decorative&quot; parameter is also used to help accessibility. It is used to mark the image as decorative, and thus uninformative, for automated screen readers. As in Excel, if this parameter is in use the &quot;description&quot; field isn't written. It is used as follows:</p>

<pre>    $worksheet-&gt;insert_image( 'E9', 'logo.png', {decorative =&gt; 1} );
</pre>
<p>Note: you must call set_row() or set_column() before insert_image() if you wish to change the default dimensions of any of the rows or columns that the image occupies. The height of a row can also change if you use a font that is larger than the default. This in turn will affect the scaling of your image. To avoid this you should explicitly set the height of the row using set_row() if it contains a font size that will change the row height.</p>
<p>BMP images must be 24 bit, true colour, bitmaps. In general it is best to avoid BMP images since they aren't compressed.</p> <h3>embed_image( $row, $col, $filename, { %options } )</h3>
<p>This method can be used to embed an image into a worksheet. The image can be in PNG, JPEG, GIF or BMP format.</p>

<pre>    $worksheet1-&gt;embed_image( 'A1', 'perl.bmp' );
    $worksheet2-&gt;embed_image( 'A1', '../images/perl.bmp' );
    $worksheet3-&gt;embed_image( 'A1', '.c:\images\perl.bmp' );
</pre>
<p>This method can be used to embed a image into a worksheet cell and have the image automatically scale to the width and height of the cell. The X/Y scaling of the image is preserved but the size of the image is adjusted to fit the largest possible width or height depending on the cell dimensions.</p>
<p>This is the equivalent of Excel's menu option to insert an image using the option to &quot;Place in Cell&quot; which is only available in Excel 365 versions from 2023 onwards. For older versions of Excel a ``#VALUE!`` error is displayed.</p>
<p>See insert_image() for the equivalent method to &quot;Place over Cells&quot;.</p>
<p>The optional &quot;options&quot; hash/hashref parameter can be used to set various options for the image. The defaults are:</p>

<pre>    %options = (
        cell_format     =&gt; format,
        url             =&gt; undef,
        tip             =&gt; undef,
        description     =&gt; $filename,
        decorative      =&gt; 0,
    );
</pre>
<p>The &quot;cell_format&quot; parameters can be an standard Format to set the formatting of the cell behind the image.</p>
<p>The &quot;url&quot; option can be use to used to add a hyperlink to an image:</p>

<pre>    $worksheet-&gt;insert_image( 'A1', 'logo.png',
        { url =&gt; 'https://github.com/jmcnamara' } );
</pre>
<p>The supported url formats are the same as those supported by the write_url() method and the same rules/limits apply.</p>
<p>The &quot;tip&quot; option can be use to used to add a mouseover tip to the hyperlink:</p>

<pre>    $worksheet-&gt;insert_image( 'A1', 'logo.png',
        {
            url =&gt; 'https://github.com/jmcnamara',
            tip =&gt; 'GitHub'
        }
    );
</pre>
<p>The &quot;description&quot; parameter can be used to specify a description or &quot;alt text&quot; string for the image. In general this would be used to provide a text description of the image to help accessibility. It is an optional parameter and defaults to the filename of the image. It can be used as follows:</p>

<pre>    $worksheet-&gt;insert_image( 'E9', 'logo.png',
                              {description =&gt; &quot;This is some alternative text&quot;} );
</pre>
<p>The optional &quot;decorative&quot; parameter is also used to help accessibility. It is used to mark the image as decorative, and thus uninformative, for automated screen readers. As in Excel, if this parameter is in use the &quot;description&quot; field isn't written. It is used as follows:</p>

<pre>    $worksheet-&gt;insert_image( 'E9', 'logo.png', {decorative =&gt; 1} );
</pre>
<p>Note: you must call set_row() or set_column() before insert_image() if you wish to change the default dimensions of any of the rows or columns that the image occupies. The height of a row can also change if you use a font that is larger than the default. This in turn will affect the scaling of your image. To avoid this you should explicitly set the height of the row using set_row() if it contains a font size that will change the row height.</p>
<p>BMP images must be 24 bit, true colour, bitmaps. In general it is best to avoid BMP images since they aren't compressed.</p> <h3>insert_chart( $row, $col, $chart, { %options } )</h3>
<p>This method can be used to insert a Chart object into a worksheet. The Chart must be created by the add_chart() Workbook method and it must have the &quot;embedded&quot; option set.</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure the chart.
    ...
    # Insert the chart into the a worksheet.
    $worksheet-&gt;insert_chart( 'E2', $chart );
</pre>
<p>See add_chart() for details on how to create the Chart object and Excel::Writer::XLSX::Chart for details on how to configure it. See also the &quot;chart_*.pl&quot; programs in the examples directory of the distro.</p>
<p>The optional &quot;options&quot; hash/hashref parameter can be used to set various options for the chart. The defaults are:</p>

<pre>    %options = (
        x_offset        =&gt; 0,
        y_offset        =&gt; 0,
        x_scale         =&gt; 1,
        y_scale         =&gt; 1,
        object_position =&gt; 1,
        description     =&gt; undef,
        decorative      =&gt; 0,
    );
</pre>
<p>The parameters &quot;x_offset&quot; and &quot;y_offset&quot; can be used to specify an offset from the top left hand corner of the cell specified by $row and $col. The offset values are in pixels.</p>

<pre>    $worksheet1-&gt;insert_chart( 'E2', $chart, { x_offset =&gt;10, y_offset =&gt; 20 });
</pre>
<p>The parameters &quot;x_scale&quot; and &quot;y_scale&quot; can be used to scale the inserted chart horizontally and vertically:</p>

<pre>    # Scale the width by 120% and the height by 150%
    $worksheet-&gt;insert_chart( 'E2', $chart, { y_scale =&gt; 1.2, y_scale =&gt; 1.5 } );
</pre>
<p>The positioning of the chart when cells are resized can be set with the &quot;object_position&quot; parameter:</p>

<pre>    $worksheet-&gt;insert_chart( 'E2', $chart, { object_position =&gt; 2 } );
</pre>
<p>The &quot;object_position&quot; parameter can have one of the following allowable values:</p>

<pre>    1. Move and size with cells.
    2. Move but don't size with cells.
    3. Don't move or size with cells.
    4. Same as Option 1, see below.
</pre>
<p>Option 4 appears in Excel as Option 1. However, the worksheet object is sized to take hidden rows or columns into account. This is generally only useful for images and not for charts.</p>
<p>The &quot;description&quot; parameter can be used to specify a description or &quot;alt text&quot; string for the chart. In general this would be used to provide a text description of the chart to help accessibility. It is an optional parameter and has no default. It can be used as follows:</p>

<pre>    $worksheet-&gt;insert_chart( 'E9', $chart, {description =&gt; 'Some alternative text'} );
</pre>
<p>The optional &quot;decorative&quot; parameter is also used to help accessibility. It is used to mark the chart as decorative, and thus uninformative, for automated screen readers. As in Excel, if this parameter is in use the &quot;description&quot; field isn't written. It is used as follows:</p>

<pre>    $worksheet-&gt;insert_chart( 'E9', $chart, {decorative =&gt; 1} );
</pre> <h3>insert_shape( $row, $col, $shape, $x, $y, $x_scale, $y_scale )</h3>
<p>This method can be used to insert a Shape object into a worksheet. The Shape must be created by the add_shape() Workbook method.</p>

<pre>    my $shape = $workbook-&gt;add_shape( name =&gt; 'My Shape', type =&gt; 'plus' );
    # Configure the shape.
    $shape-&gt;set_text('foo');
    ...
    # Insert the shape into the a worksheet.
    $worksheet-&gt;insert_shape( 'E2', $shape );
</pre>
<p>See add_shape() for details on how to create the Shape object and Excel::Writer::XLSX::Shape for details on how to configure it.</p>
<p>The $x, $y, $x_scale and $y_scale parameters are optional.</p>
<p>The parameters $x and $y can be used to specify an offset from the top left hand corner of the cell specified by $row and $col. The offset values are in pixels.</p>

<pre>    $worksheet1-&gt;insert_shape( 'E2', $chart, 3, 3 );
</pre>
<p>The parameters $x_scale and $y_scale can be used to scale the inserted shape horizontally and vertically:</p>

<pre>    # Scale the width by 120% and the height by 150%
    $worksheet-&gt;insert_shape( 'E2', $shape, 0, 0, 1.2, 1.5 );
</pre>
<p>See also the &quot;shape*.pl&quot; programs in the examples directory of the distro.</p> <h3>insert_button( $row, $col, { %options })</h3>
<p>The insert_button() method can be used to insert an Excel form button into a worksheet.</p>
<p>This method is generally only useful when used in conjunction with the Workbook add_vba_project() method to tie the button to a macro from an embedded VBA project:</p>

<pre>    my $workbook  = Excel::Writer::XLSX-&gt;new( 'file.xlsm' );
    ...
    $workbook-&gt;add_vba_project( './vbaProject.bin' );
    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro' } );
</pre>
<p>The properties of the button that can be set are:</p>

<pre>    macro
    caption
    width
    height
    x_scale
    y_scale
    x_offset
    y_offset
    description
</pre>
<dl> 
<dt>Option: macro</dt> 
<dd>This option is used to set the macro that the button will invoke when the user clicks on it. The macro should be included using the Workbook add_vba_project() method shown above.  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro' } );
    </pre> <p>The default macro is &quot;ButtonX_Click&quot; where X is the button number.</p> </dd> 
<dt>Option: caption</dt> 
<dd>This option is used to set the caption on the button. The default is &quot;Button X&quot; where X is the button number.  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro', caption =&gt; 'Hello' } );
    </pre> </dd> 
<dt>Option: width</dt> 
<dd>This option is used to set the width of the button in pixels.  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro', width =&gt; 128 } );
    </pre> <p>The default button width is 64 pixels which is the width of a default cell.</p> </dd> 
<dt>Option: height</dt> 
<dd>This option is used to set the height of the button in pixels.  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro', height =&gt; 40 } );
    </pre> <p>The default button height is 20 pixels which is the height of a default cell.</p> </dd> 
<dt>Option: x_scale</dt> 
<dd>This option is used to set the width of the button as a factor of the default width.  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro', x_scale =&gt; 2.0 );
    </pre> </dd> 
<dt>Option: y_scale</dt> 
<dd>This option is used to set the height of the button as a factor of the default height.  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro', y_scale =&gt; 2.0 );
    </pre> </dd> 
<dt>Option: x_offset</dt> 
<dd>This option is used to change the x offset, in pixels, of a button within a cell:  <pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro', x_offset =&gt; 2 );
    </pre> </dd> 
<dt>Option: y_offset</dt> 
<dd>This option is used to change the y offset, in pixels, of a comment within a cell.</dd> 
<dt>Option: description</dt> 
<dd>The option is used to specify a description or &quot;alt text&quot; string for the button.</dd>
</dl>
<p>Note: Button is the only Excel form element that is available in Excel::Writer::XLSX. Form elements represent a lot of work to implement and the underlying VML syntax isn't very much fun.</p> <h3><b>data_validation()</b></h3>
<p>The data_validation() method is used to construct an Excel data validation or to limit the user input to a dropdown list of values.</p>

<pre>    $worksheet-&gt;data_validation('B3',
        {
            validate =&gt; 'integer',
            criteria =&gt; '&gt;',
            value    =&gt; 100,
        });
    $worksheet-&gt;data_validation('B5:B9',
        {
            validate =&gt; 'list',
            value    =&gt; ['open', 'high', 'close'],
        });
</pre>
<p>This method contains a lot of parameters and is described in detail in a separate section &quot;DATA VALIDATION IN EXCEL&quot;.</p>
<p>See also the &quot;data_validate.pl&quot; program in the examples directory of the distro</p> <h3><b>conditional_formatting()</b></h3>
<p>The conditional_formatting() method is used to add formatting to a cell or range of cells based on user defined criteria.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:J10',
        {
            type     =&gt; 'cell',
            criteria =&gt; '&gt;=',
            value    =&gt; 50,
            format   =&gt; $format1,
        }
    );
</pre>
<p>This method contains a lot of parameters and is described in detail in a separate section &quot;CONDITIONAL FORMATTING IN EXCEL&quot;.</p>
<p>See also the &quot;conditional_format.pl&quot; program in the examples directory of the distro</p> <h3><b>add_sparkline()</b></h3>
<p>The add_sparkline() worksheet method is used to add sparklines to a cell or a range of cells.</p>

<pre>    $worksheet-&gt;add_sparkline(
        {
            location =&gt; 'F2',
            range    =&gt; 'Sheet1!A2:E2',
            type     =&gt; 'column',
            style    =&gt; 12,
        }
    );
</pre>
<p>This method contains a lot of parameters and is described in detail in a separate section &quot;SPARKLINES IN EXCEL&quot;.</p>
<p>See also the &quot;sparklines1.pl&quot; and &quot;sparklines2.pl&quot; example programs in the &quot;examples&quot; directory of the distro.</p>
<p><b>Note:</b> Sparklines are a feature of Excel 2010+ only. You can write them to an XLSX file that can be read by Excel 2007 but they won't be displayed.</p> <h3><b>add_table()</b></h3>
<p>The add_table() method is used to group a range of cells into an Excel Table.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { ... } );
</pre>
<p>This method contains a lot of parameters and is described in detail in a separate section &quot;TABLES IN EXCEL&quot;.</p>
<p>See also the &quot;tables.pl&quot; program in the examples directory of the distro</p> <h3><b>get_name()</b></h3>
<p>The get_name() method is used to retrieve the name of a worksheet. For example:</p>

<pre>    for my $sheet ( $workbook-&gt;sheets() ) {
        print $sheet-&gt;get_name();
    }
</pre>
<p>For reasons related to the design of Excel::Writer::XLSX and to the internals of Excel there is no set_name() method. The only way to set the worksheet name is via the add_worksheet() method.</p> <h3><b>activate()</b></h3>
<p>The activate() method is used to specify which worksheet is initially visible in a multi-sheet workbook:</p>

<pre>    $worksheet1 = $workbook-&gt;add_worksheet( 'To' );
    $worksheet2 = $workbook-&gt;add_worksheet( 'the' );
    $worksheet3 = $workbook-&gt;add_worksheet( 'wind' );
    $worksheet3-&gt;activate();
</pre>
<p>This is similar to the Excel VBA activate method. More than one worksheet can be selected via the select() method, see below, however only one worksheet can be active.</p>
<p>The default active worksheet is the first worksheet.</p> <h3><b>select()</b></h3>
<p>The select() method is used to indicate that a worksheet is selected in a multi-sheet workbook:</p>

<pre>    $worksheet1-&gt;activate();
    $worksheet2-&gt;select();
    $worksheet3-&gt;select();
</pre>
<p>A selected worksheet has its tab highlighted. Selecting worksheets is a way of grouping them together so that, for example, several worksheets could be printed in one go. A worksheet that has been activated via the activate() method will also appear as selected.</p> <h3><b>hide()</b></h3>
<p>The hide() method is used to hide a worksheet:</p>

<pre>    $worksheet2-&gt;hide();
</pre>
<p>You may wish to hide a worksheet in order to avoid confusing a user with intermediate data or calculations.</p>
<p>A hidden worksheet can not be activated or selected so this method is mutually exclusive with the activate() and select() methods. In addition, since the first worksheet will default to being the active worksheet, you cannot hide the first worksheet without activating another sheet:</p>

<pre>    $worksheet2-&gt;activate();
    $worksheet1-&gt;hide();
</pre> <h3><b>very_hidden()</b></h3>
<p>The very_hidden() method can be used to hide a worksheet similar to the hide() method. The difference is that the worksheet cannot be unhidden in the the Excel user interface. The Excel worksheet &quot;xlSheetVeryHidden&quot; option can only be unset programmatically by VBA.</p> <h3><b>set_first_sheet()</b></h3>
<p>The activate() method determines which worksheet is initially selected. However, if there are a large number of worksheets the selected worksheet may not appear on the screen. To avoid this you can select which is the leftmost visible worksheet using set_first_sheet():</p>

<pre>    for ( 1 .. 20 ) {
        $workbook-&gt;add_worksheet;
    }
    $worksheet21 = $workbook-&gt;add_worksheet();
    $worksheet22 = $workbook-&gt;add_worksheet();
    $worksheet21-&gt;set_first_sheet();
    $worksheet22-&gt;activate();
</pre>
<p>This method is not required very often. The default value is the first worksheet.</p> <h3>protect( $password, \%options )</h3>
<p>The protect() method is used to protect a worksheet from modification:</p>

<pre>    $worksheet-&gt;protect();
</pre>
<p>The protect() method also has the effect of enabling a cell's &quot;locked&quot; and &quot;hidden&quot; properties if they have been set. A <i>locked</i> cell cannot be edited and this property is on by default for all cells. A <i>hidden</i> cell will display the results of a formula but not the formula itself.</p>
<p>See the &quot;protection.pl&quot; program in the examples directory of the distro for an illustrative example and the &quot;set_locked&quot; and &quot;set_hidden&quot; format methods in &quot;CELL FORMATTING&quot;.</p>
<p>You can optionally add a password to the worksheet protection:</p>

<pre>    $worksheet-&gt;protect( 'drowssap' );
</pre>
<p>The password should be an ASCII string. Passing the empty string '' is the same as turning on protection without a password.</p>
<p>Note, the worksheet level password in Excel provides very weak protection. It does not encrypt your data and is very easy to deactivate. Full workbook encryption is not supported by &quot;Excel::Writer::XLSX&quot; since it requires a completely different file format and would take several man months to implement.</p>
<p>You can specify which worksheet elements you wish to protect by passing a hash_ref with any or all of the following keys:</p>

<pre>    # Default shown.
    %options = (
        objects               =&gt; 0,
        scenarios             =&gt; 0,
        format_cells          =&gt; 0,
        format_columns        =&gt; 0,
        format_rows           =&gt; 0,
        insert_columns        =&gt; 0,
        insert_rows           =&gt; 0,
        insert_hyperlinks     =&gt; 0,
        delete_columns        =&gt; 0,
        delete_rows           =&gt; 0,
        select_locked_cells   =&gt; 1,
        sort                  =&gt; 0,
        autofilter            =&gt; 0,
        pivot_tables          =&gt; 0,
        select_unlocked_cells =&gt; 1,
    );
</pre>
<p>The default boolean values are shown above. Individual elements can be protected as follows:</p>

<pre>    $worksheet-&gt;protect( 'drowssap', { insert_rows =&gt; 1 } );
</pre>
<p>For chartsheets the allowable options and default values are:</p>

<pre>    %options = (
        objects               =&gt; 1,
        content               =&gt; 1,
    );
</pre> <h3>unprotect_range( $cell_range, $range_name )</h3>
<p>The unprotect_range() method is used to unprotect ranges in a protected worksheet. It can be used to set a single range or multiple ranges:</p>

<pre>    $worksheet-&gt;unprotect_range( 'A1' );
    $worksheet-&gt;unprotect_range( 'C1' );
    $worksheet-&gt;unprotect_range( 'E1:E3' );
    $worksheet-&gt;unprotect_range( 'G1:K100' );
</pre>
<p>As in Excel the ranges are given sequential names like &quot;Range1&quot; and &quot;Range2&quot; but a user defined name can also be specified:</p>

<pre>    $worksheet-&gt;unprotect_range( 'G4:I6', 'MyRange' );
</pre> <h3>set_selection( $first_row, $first_col, $last_row, $last_col )</h3>
<p>This method can be used to specify which cell or cells are selected in a worksheet. The most common requirement is to select a single cell, in which case $last_row and $last_col can be omitted. The active cell within a selected range is determined by the order in which $first and $last are specified. It is also possible to specify a cell or a range using A1 notation. See the note about &quot;Cell notation&quot;.</p>
<p>Examples:</p>

<pre>    $worksheet1-&gt;set_selection( 3, 3 );          # 1. Cell D4.
    $worksheet2-&gt;set_selection( 3, 3, 6, 6 );    # 2. Cells D4 to G7.
    $worksheet3-&gt;set_selection( 6, 6, 3, 3 );    # 3. Cells G7 to D4.
    $worksheet4-&gt;set_selection( 'D4' );          # Same as 1.
    $worksheet5-&gt;set_selection( 'D4:G7' );       # Same as 2.
    $worksheet6-&gt;set_selection( 'G7:D4' );       # Same as 3.
</pre>
<p>The default cell selections is (0, 0), 'A1'.</p> <h3>set_top_left_cell( $row, $col )</h3>
<p>This method can be used to set the top leftmost visible cell in the worksheet:</p>

<pre>    $worksheet-&gt;set_top_left_cell( 31, 26 );
    # Same as:
    $worksheet-&gt;set_top_left_cell( 'AA32' );
</pre>
<p>You can also use A1 notation, as shown above, see the note about &quot;Cell notation&quot;.</p> <h3>set_row( $row, $height, $format, $hidden, $level, $collapsed )</h3>
<p>This method can be used to change the default properties of a row. All parameters apart from $row are optional.</p>
<p>The most common use for this method is to change the height of a row.</p>

<pre>    $worksheet-&gt;set_row( 0, 20 );    # Row 1 height set to 20
</pre>
<p>Note: the row height is in Excel character units. To set the height in pixels use the set_row_pixels() method, see below.</p>
<p>If you wish to set the format without changing the height you can pass &quot;undef&quot; as the height parameter:</p>

<pre>    $worksheet-&gt;set_row( 0, undef, $format );
</pre>
<p>The $format parameter will be applied to any cells in the row that don't have a format. For example</p>

<pre>    $worksheet-&gt;set_row( 0, undef, $format1 );    # Set the format for row 1
    $worksheet-&gt;write( 'A1', 'Hello' );           # Defaults to $format1
    $worksheet-&gt;write( 'B1', 'Hello', $format2 ); # Keeps $format2
</pre>
<p>If you wish to define a row format in this way you should call the method before any calls to write(). Calling it afterwards will overwrite any format that was previously specified.</p>
<p>The $hidden parameter should be set to 1 if you wish to hide a row. This can be used, for example, to hide intermediary steps in a complicated calculation:</p>

<pre>    $worksheet-&gt;set_row( 0, 20,    $format, 1 );
    $worksheet-&gt;set_row( 1, undef, undef,   1 );
</pre>
<p>The $level parameter is used to set the outline level of the row. Outlines are described in &quot;OUTLINES AND GROUPING IN EXCEL&quot;. Adjacent rows with the same outline level are grouped together into a single outline.</p>
<p>The following example sets an outline level of 1 for rows 2 and 3 (zero-indexed):</p>

<pre>    $worksheet-&gt;set_row( 1, undef, undef, 0, 1 );
    $worksheet-&gt;set_row( 2, undef, undef, 0, 1 );
</pre>
<p>The $hidden parameter can also be used to hide collapsed outlined rows when used in conjunction with the $level parameter.</p>

<pre>    $worksheet-&gt;set_row( 1, undef, undef, 1, 1 );
    $worksheet-&gt;set_row( 2, undef, undef, 1, 1 );
</pre>
<p>For collapsed outlines you should also indicate which row has the collapsed &quot;+&quot; symbol using the optional $collapsed parameter.</p>

<pre>    $worksheet-&gt;set_row( 3, undef, undef, 0, 0, 1 );
</pre>
<p>For a more complete example see the &quot;outline.pl&quot; and &quot;outline_collapsed.pl&quot; programs in the examples directory of the distro.</p>
<p>Excel allows up to 7 outline levels. Therefore the $level parameter should be in the range &quot;0 &lt;= $level &lt;= 7&quot;.</p> <h3>set_row_pixels( $row, $height, $format, $hidden, $level, $collapsed )</h3>
<p>This method is the same as set_row() except that $height is in pixels.</p>

<pre>    $worksheet-&gt;set_row       ( 0, 24 );    # Set row height in character units
    $worksheet-&gt;set_row_pixels( 1, 18 );    # Set row to same height in pixels
</pre> <h3>set_column( $first_col, $last_col, $width, $format, $hidden, $level, $collapsed )</h3>
<p>This method can be used to change the default properties of a single column or a range of columns. All parameters apart from $first_col and $last_col are optional.</p>
<p>If set_column() is applied to a single column the value of $first_col and $last_col should be the same. In the case where $last_col is zero it is set to the same value as $first_col.</p>
<p>It is also possible, and generally clearer, to specify a column range using the form of A1 notation used for columns. See the note about &quot;Cell notation&quot;.</p>
<p>Examples:</p>

<pre>    $worksheet-&gt;set_column( 0, 0, 20 );    # Column  A   width set to 20
    $worksheet-&gt;set_column( 1, 3, 30 );    # Columns B-D width set to 30
    $worksheet-&gt;set_column( 'E:E', 20 );   # Column  E   width set to 20
    $worksheet-&gt;set_column( 'F:H', 30 );   # Columns F-H width set to 30
</pre>
<p>The width corresponds to the column width value that is specified in Excel. It is approximately equal to the length of a string in the default font of Calibri 11. To set the width in pixels use the set_column_pixels() method, see below.</p>
<p>See also the autofit() method to set the column widths based on the data in the column, approximately.</p>
<p>As usual the $format parameter is optional, for additional information, see &quot;CELL FORMATTING&quot;. If you wish to set the format without changing the width you can pass &quot;undef&quot; as the width parameter:</p>

<pre>    $worksheet-&gt;set_column( 0, 0, undef, $format );
</pre>
<p>The $format parameter will be applied to any cells in the column that don't have a format. For example</p>

<pre>    $worksheet-&gt;set_column( 'A:A', undef, $format1 );    # Set format for col 1
    $worksheet-&gt;write( 'A1', 'Hello' );                  # Defaults to $format1
    $worksheet-&gt;write( 'A2', 'Hello', $format2 );        # Keeps $format2
</pre>
<p>If you wish to define a column format in this way you should call the method before any calls to write(). If you call it afterwards it won't have any effect.</p>
<p>A default row format takes precedence over a default column format</p>

<pre>    $worksheet-&gt;set_row( 0, undef, $format1 );           # Set format for row 1
    $worksheet-&gt;set_column( 'A:A', undef, $format2 );    # Set format for col 1
    $worksheet-&gt;write( 'A1', 'Hello' );                  # Defaults to $format1
    $worksheet-&gt;write( 'A2', 'Hello' );                  # Defaults to $format2
</pre>
<p>The $hidden parameter should be set to 1 if you wish to hide a column. This can be used, for example, to hide intermediary steps in a complicated calculation:</p>

<pre>    $worksheet-&gt;set_column( 'D:D', 20,    $format, 1 );
    $worksheet-&gt;set_column( 'E:E', undef, undef,   1 );
</pre>
<p>The $level parameter is used to set the outline level of the column. Outlines are described in &quot;OUTLINES AND GROUPING IN EXCEL&quot;. Adjacent columns with the same outline level are grouped together into a single outline.</p>
<p>The following example sets an outline level of 1 for columns B to G:</p>

<pre>    $worksheet-&gt;set_column( 'B:G', undef, undef, 0, 1 );
</pre>
<p>The $hidden parameter can also be used to hide collapsed outlined columns when used in conjunction with the $level parameter.</p>

<pre>    $worksheet-&gt;set_column( 'B:G', undef, undef, 1, 1 );
</pre>
<p>For collapsed outlines you should also indicate which row has the collapsed &quot;+&quot; symbol using the optional $collapsed parameter.</p>

<pre>    $worksheet-&gt;set_column( 'H:H', undef, undef, 0, 0, 1 );
</pre>
<p>For a more complete example see the &quot;outline.pl&quot; and &quot;outline_collapsed.pl&quot; programs in the examples directory of the distro.</p>
<p>Excel allows up to 7 outline levels. Therefore the $level parameter should be in the range &quot;0 &lt;= $level &lt;= 7&quot;.</p> <h3>set_column_pixels( $first_col, $last_col, $width, $format, $hidden, $level, $collapsed )</h3>
<p>This method is the same as set_column() except that $width is in pixels.</p>

<pre>    $worksheet-&gt;set_column       ( 0, 0, 10 ); # Column A width set to 10 in character units
    $worksheet-&gt;set_column_pixels( 1, 1, 75 ); # Column B set to the same width in pixels
</pre> <h3>set_default_row( $height, $hide_unused_rows )</h3>
<p>The set_default_row() method is used to set the limited number of default row properties allowed by Excel. These are the default height and the option to hide unused rows.</p>

<pre>    $worksheet-&gt;set_default_row( 24 );  # Set the default row height to 24.
</pre>
<p>The option to hide unused rows is used by Excel as an optimisation so that the user can hide a large number of rows without generating a very large file with an entry for each hidden row.</p>

<pre>    $worksheet-&gt;set_default_row( undef, 1 );
</pre>
<p>See the &quot;hide_row_col.pl&quot; example program.</p> <h3>autofit($max_width)</h3>
<p>Autofit the worksheet column widths to the widest data in the column, approximately.</p>

<pre>    $worksheet-&gt;autofit();
</pre>
<p>Excel autofits columns at runtime when it has access to all of the required worksheet information as well as the Windows functions for calculating display areas based on fonts and formatting. Excel::Writer::XLSX doesn't have access to these Windows functions so it simulates autofit by calculating string widths based on metrics taken from Excel. This isn't perfect but for most cases it should be sufficient and indistinguishable from the output of Excel. However there are some limitations to be aware of when using this method:</p>
<ul> <li>It is based on the default Excel font type and size of Calibri 11. It will not give accurate results for other fonts or font sizes.</li> <li>It doesn't take formatting of numbers or dates account, although this may be addressed in a later version.</li> <li>Autofit is a relatively expensive operation since it performs a calculation for all the populated cells in a worksheet. See the note on performance below.</li>
</ul>
<p>For cases that don't match your desired output you can set explicit column widths via set_column() or set_column_pixels() method ignores columns that have already been explicitly set if the width is greater than the calculated autofit width. Alternatively, setting the column width explicitly after calling autofit() will override the autofit value. You can also set an upper limit using the optional $max_width parameter as explained below.</p>
<p>Excel autofits very long strings up to limit of 1790 pixels/255 characters. This is often too wide to display on a single screen at normal zoom. As such the optional $max_width parameter is provided to enable a smaller upper pixel limit for autofitting long strings. A value of 300 pixels is recommended as a good compromise between column width and readability:</p>

<pre>    $worksheet-&gt;autofit(300);
</pre>
<p>If you need more control over the autofit effect you can use the Excel::Writer::XLSX::Utility xl_cell_autofit_width() function to calculate the autofit width for a cell value. This is the same calculation used internally by autofit().</p> <h3>outline_settings( $visible, $symbols_below, $symbols_right, $auto_style )</h3>
<p>The outline_settings() method is used to control the appearance of outlines in Excel. Outlines are described in &quot;OUTLINES AND GROUPING IN EXCEL&quot;.</p>
<p>The $visible parameter is used to control whether or not outlines are visible. Setting this parameter to 0 will cause all outlines on the worksheet to be hidden. They can be unhidden in Excel by means of the &quot;Show Outline Symbols&quot; command button. The default setting is 1 for visible outlines.</p>

<pre>    $worksheet-&gt;outline_settings( 0 );
</pre>
<p>The $symbols_below parameter is used to control whether the row outline symbol will appear above or below the outline level bar. The default setting is 1 for symbols to appear below the outline level bar.</p>
<p>The $symbols_right parameter is used to control whether the column outline symbol will appear to the left or the right of the outline level bar. The default setting is 1 for symbols to appear to the right of the outline level bar.</p>
<p>The $auto_style parameter is used to control whether the automatic outline generator in Excel uses automatic styles when creating an outline. This has no effect on a file generated by &quot;Excel::Writer::XLSX&quot; but it does have an effect on how the worksheet behaves after it is created. The default setting is 0 for &quot;Automatic Styles&quot; to be turned off.</p>
<p>The default settings for all of these parameters correspond to Excel's default parameters.</p>
<p>The worksheet parameters controlled by outline_settings() are rarely used.</p> <h3>freeze_panes( $row, $col, $top_row, $left_col )</h3>
<p>This method can be used to divide a worksheet into horizontal or vertical regions known as panes and to also &quot;freeze&quot; these panes so that the splitter bars are not visible. This is the same as the &quot;Window-&gt;Freeze Panes&quot; menu command in Excel</p>
<p>The parameters $row and $col are used to specify the location of the split. It should be noted that the split is specified at the top or left of a cell and that the method uses zero based indexing. Therefore to freeze the first row of a worksheet it is necessary to specify the split at row 2 (which is 1 as the zero-based index). This might lead you to think that you are using a 1 based index but this is not the case.</p>
<p>You can set one of the $row and $col parameters as zero if you do not want either a vertical or horizontal split.</p>
<p>Examples:</p>

<pre>    $worksheet-&gt;freeze_panes( 1, 0 );    # Freeze the first row
    $worksheet-&gt;freeze_panes( 'A2' );    # Same using A1 notation
    $worksheet-&gt;freeze_panes( 0, 1 );    # Freeze the first column
    $worksheet-&gt;freeze_panes( 'B1' );    # Same using A1 notation
    $worksheet-&gt;freeze_panes( 1, 2 );    # Freeze first row and first 2 columns
    $worksheet-&gt;freeze_panes( 'C2' );    # Same using A1 notation
</pre>
<p>The parameters $top_row and $left_col are optional. They are used to specify the top-most or left-most visible row or column in the scrolling region of the panes. For example to freeze the first row and to have the scrolling region begin at row twenty:</p>

<pre>    $worksheet-&gt;freeze_panes( 1, 0, 20, 0 );
</pre>
<p>You cannot use A1 notation for the $top_row and $left_col parameters.</p>
<p>See also the &quot;panes.pl&quot; program in the &quot;examples&quot; directory of the distribution.</p> <h3>split_panes( $y, $x, $top_row, $left_col )</h3>
<p>This method can be used to divide a worksheet into horizontal or vertical regions known as panes. This method is different from the freeze_panes() method in that the splits between the panes will be visible to the user and each pane will have its own scroll bars.</p>
<p>The parameters $y and $x are used to specify the vertical and horizontal position of the split. The units for $y and $x are the same as those used by Excel to specify row height and column width. However, the vertical and horizontal units are different from each other. Therefore you must specify the $y and $x parameters in terms of the row heights and column widths that you have set or the default values which are 15 for a row and 8.43 for a column.</p>
<p>You can set one of the $y and $x parameters as zero if you do not want either a vertical or horizontal split. The parameters $top_row and $left_col are optional. They are used to specify the top-most or left-most visible row or column in the bottom-right pane.</p>
<p>Example:</p>

<pre>    $worksheet-&gt;split_panes( 15, 0,   );    # First row
    $worksheet-&gt;split_panes( 0,  8.43 );    # First column
    $worksheet-&gt;split_panes( 15, 8.43 );    # First row and column
</pre>
<p>You cannot use A1 notation with this method.</p>
<p>See also the freeze_panes() method and the &quot;panes.pl&quot; program in the &quot;examples&quot; directory of the distribution.</p> <h3>merge_range( $first_row, $first_col, $last_row, $last_col, $token, $format )</h3>
<p>The merge_range() method allows you to merge cells that contain other types of alignment in addition to the merging:</p>

<pre>    my $format = $workbook-&gt;add_format(
        border =&gt; 6,
        valign =&gt; 'vcenter',
        align  =&gt; 'center',
    );
    $worksheet-&gt;merge_range( 'B3:D4', 'Vertical and horizontal', $format );
</pre>
<p>merge_range() writes its $token argument using the worksheet write() method. Therefore it will handle numbers, strings, formulas or urls as required. If you need to specify the required &quot;write_*()&quot; method use the merge_range_type() method, see below.</p>
<p>The full possibilities of this method are shown in the &quot;merge3.pl&quot; to &quot;merge6.pl&quot; programs in the &quot;examples&quot; directory of the distribution.</p> <h3>merge_range_type( $type, $first_row, $first_col, $last_row, $last_col, ... )</h3>
<p>The merge_range() method, see above, uses write() to insert the required data into to a merged range. However, there may be times where this isn't what you require so as an alternative the &quot;merge_range_type ()&quot; method allows you to specify the type of data you wish to write. For example:</p>

<pre>    $worksheet-&gt;merge_range_type( 'number',  'B2:C2', 123,    $format1 );
    $worksheet-&gt;merge_range_type( 'string',  'B4:C4', 'foo',  $format2 );
    $worksheet-&gt;merge_range_type( 'formula', 'B6:C6', '=1+2', $format3 );
</pre>
<p>The $type must be one of the following, which corresponds to a &quot;write_*()&quot; method:</p>

<pre>    'number'
    'string'
    'formula'
    'array_formula'
    'blank'
    'rich_string'
    'date_time'
    'url'
</pre>
<p>Any arguments after the range should be whatever the appropriate method accepts:</p>

<pre>    $worksheet-&gt;merge_range_type( 'rich_string', 'B8:C8',
                                  'This is ', $bold, 'bold', $format4 );
</pre>
<p>Note, you must always pass a $format object as an argument, even if it is a default format.</p> <h3>set_zoom( $scale )</h3>
<p>Set the worksheet zoom factor in the range &quot;10 &lt;= $scale &lt;= 400&quot;:</p>

<pre>    $worksheet1-&gt;set_zoom( 50 );
    $worksheet2-&gt;set_zoom( 75 );
    $worksheet3-&gt;set_zoom( 300 );
    $worksheet4-&gt;set_zoom( 400 );
</pre>
<p>The default zoom factor is 100. You cannot zoom to &quot;Selection&quot; because it is calculated by Excel at run-time.</p>
<p>Note, set_zoom() does not affect the scale of the printed page. For that you should use set_print_scale().</p> <h3><b>right_to_left()</b></h3>
<p>The right_to_left() method is used to change the default direction of the worksheet from left-to-right, with the A1 cell in the top left, to right-to-left, with the A1 cell in the top right.</p>

<pre>    $worksheet-&gt;right_to_left();
</pre>
<p>This is useful when creating Arabic, Hebrew or other near or far eastern worksheets that use right-to-left as the default direction.</p> <h3><b>hide_zero()</b></h3>
<p>The hide_zero() method is used to hide any zero values that appear in cells.</p>

<pre>    $worksheet-&gt;hide_zero();
</pre>
<p>In Excel this option is found under Tools-&gt;Options-&gt;View.</p> <h3>set_background( $filename )</h3>
<p>The set_background() method can be used to set the background image for the worksheet:</p>

<pre>    $worksheet-&gt;set_background( 'logo.png' )
</pre>
<p>The set_background() method supports all the image formats supported by insert_image().</p>
<p>Some people use this method to add a watermark background to their document. However, Microsoft recommends using a header image to set a watermark &lt;https://support.microsoft.com/en-us/office/add-a-watermark-in-excel-a372182a-d733-484e-825c-18ddf3edf009&gt;. The choice of method depends on whether you want the watermark to be visible in normal viewing mode or just when the file is printed. In Excel::Writer::XLSX you can get the header watermark effect using set_header():</p>

<pre>    $worksheet-&gt;set_header( '&amp;C&amp;G', undef, { image_center =&gt; 'watermark.png' } )
</pre> <h3><b>set_tab_color()</b></h3>
<p>The set_tab_color() method is used to change the colour of the worksheet tab. You can use one of the standard colour names provided by the Format object or a Html style &quot;#RRGGBB&quot; colour. See &quot;WORKING WITH COLOURS&quot;.</p>

<pre>    $worksheet1-&gt;set_tab_color( 'red' );
    $worksheet2-&gt;set_tab_color( '#FF6600' );
</pre>
<p>See the &quot;tab_colors.pl&quot; program in the examples directory of the distro.</p> <h3>autofilter( $first_row, $first_col, $last_row, $last_col )</h3>
<p>This method allows an autofilter to be added to a worksheet. An autofilter is a way of adding drop down lists to the headers of a 2D range of worksheet data. This allows users to filter the data based on simple criteria so that some data is shown and some is hidden.</p>
<p>To add an autofilter to a worksheet:</p>

<pre>    $worksheet-&gt;autofilter( 0, 0, 10, 3 );
    $worksheet-&gt;autofilter( 'A1:D11' );    # Same as above in A1 notation.
</pre>
<p>Filter conditions can be applied using the filter_column() or filter_column_list() method.</p>
<p>See the &quot;autofilter.pl&quot; program in the examples directory of the distro for a more detailed example.</p> <h3>filter_column( $column, $expression )</h3>
<p>The &quot;filter_column&quot; method can be used to filter columns in a autofilter range based on simple conditions.</p>
<p><b>NOTE:</b> It isn't sufficient to just specify the filter condition. You must also hide any rows that don't match the filter condition. Rows are hidden using the set_row() &quot;visible&quot; parameter. &quot;Excel::Writer::XLSX&quot; cannot do this automatically since it isn't part of the file format. See the &quot;autofilter.pl&quot; program in the examples directory of the distro for an example.</p>
<p>The conditions for the filter are specified using simple expressions:</p>

<pre>    $worksheet-&gt;filter_column( 'A', 'x &gt; 2000' );
    $worksheet-&gt;filter_column( 'B', 'x &gt; 2000 and x &lt; 5000' );
</pre>
<p>The $column parameter can either be a zero indexed column number or a string column name.</p>
<p>The following operators are available:</p>

<pre>    Operator        Synonyms
       ==           =   eq  =~
       !=           &lt;&gt;  ne  !=
       &gt;
       &lt;
       &gt;=
       &lt;=
       and          &amp;&amp;
       or           ||
</pre>
<p>The operator synonyms are just syntactic sugar to make you more comfortable using the expressions. It is important to remember that the expressions will be interpreted by Excel and not by perl.</p>
<p>An expression can comprise a single statement or two statements separated by the &quot;and&quot; and &quot;or&quot; operators. For example:</p>

<pre>    'x &lt;  2000'
    'x &gt;  2000'
    'x == 2000'
    'x &gt;  2000 and x &lt;  5000'
    'x == 2000 or  x == 5000'
</pre>
<p>Filtering of blank or non-blank data can be achieved by using a value of &quot;Blanks&quot; or &quot;NonBlanks&quot; in the expression:</p>

<pre>    'x == Blanks'
    'x == NonBlanks'
</pre>
<p>Excel also allows some simple string matching operations:</p>

<pre>    'x =~ b*'   # begins with b
    'x !~ b*'   # doesn't begin with b
    'x =~ *b'   # ends with b
    'x !~ *b'   # doesn't end with b
    'x =~ *b*'  # contains b
    'x !~ *b*'  # doesn't contains b
</pre>
<p>You can also use &quot;*&quot; to match any character or number and &quot;?&quot; to match any single character or number. No other regular expression quantifier is supported by Excel's filters. Excel's regular expression characters can be escaped using &quot;~&quot;.</p>
<p>The placeholder variable &quot;x&quot; in the above examples can be replaced by any simple string. The actual placeholder name is ignored internally so the following are all equivalent:</p>

<pre>    'x     &lt; 2000'
    'col   &lt; 2000'
    'Price &lt; 2000'
</pre>
<p>Also, note that a filter condition can only be applied to a column in a range specified by the autofilter() Worksheet method.</p>
<p>See the &quot;autofilter.pl&quot; program in the examples directory of the distro for a more detailed example.</p>
<p><b>Note</b> Spreadsheet::WriteExcel supports Top 10 style filters. These aren't currently supported by Excel::Writer::XLSX but may be added later.</p> <h3>filter_column_list( $column, @matches )</h3>
<p>Prior to Excel 2007 it was only possible to have either 1 or 2 filter conditions such as the ones shown above in the &quot;filter_column&quot; method.</p>
<p>Excel 2007 introduced a new list style filter where it is possible to specify 1 or more 'or' style criteria. For example if your column contained data for the first six months the initial data would be displayed as all selected as shown on the left. Then if you selected 'March', 'April' and 'May' they would be displayed as shown on the right.</p>

<pre>    No criteria selected      Some criteria selected.
    [/] (Select all)          [X] (Select all)
    [/] January               [ ] January
    [/] February              [ ] February
    [/] March                 [/] March
    [/] April                 [/] April
    [/] May                   [/] May
    [/] June                  [ ] June
</pre>
<p>The filter_column_list() method can be used to represent these types of filters:</p>

<pre>    $worksheet-&gt;filter_column_list( 'A', 'March', 'April', 'May' );
</pre>
<p>The $column parameter can either be a zero indexed column number or a string column name.</p>
<p>One or more criteria can be selected:</p>

<pre>    $worksheet-&gt;filter_column_list( 0, 'March' );
    $worksheet-&gt;filter_column_list( 1, 100, 110, 120, 130 );
</pre>
<p><b>NOTE:</b> It isn't sufficient to just specify the filter condition. You must also hide any rows that don't match the filter condition. Rows are hidden using the set_row() &quot;visible&quot; parameter. &quot;Excel::Writer::XLSX&quot; cannot do this automatically since it isn't part of the file format. See the &quot;autofilter.pl&quot; program in the examples directory of the distro for an example.</p> <h3>convert_date_time( $date_string )</h3>
<p>The convert_date_time() method is used internally by the write_date_time() method to convert date strings to a number that represents an Excel date and time.</p>
<p>It is exposed as a public method for utility purposes.</p>
<p>The $date_string format is detailed in the write_date_time() method.</p> <h3><b>set_vba_name()</b></h3>
<p>The Worksheet set_vba_name() method can be used to set the VBA codename for the worksheet (there is a similar method for the workbook VBA name). This is sometimes required when a &quot;vbaProject&quot; macro included via add_vba_project() refers to the worksheet. The default Excel VBA name of &quot;Sheet1&quot;, etc., is used if a user defined name isn't specified.</p>
<p>See also &quot;WORKING WITH VBA MACROS&quot;.</p> <h3><b>ignore_errors()</b></h3>
<p>The ignore_errors() method can be used to ignore various worksheet cell errors/warnings. For example the following code writes a string that looks like a number:</p>

<pre>    $worksheet-&gt;write_string('D2', '123');
</pre>
<p>This causes Excel to display a small green triangle in the top left hand corner of the cell to indicate an error/warning.</p>
<p>Sometimes these warnings are useful indicators that there is an issue in the spreadsheet but sometimes it is preferable to turn them off. Warnings can be turned off at the Excel level for all workbooks and worksheets by using the using &quot;Excel options -&gt; Formulas -&gt; Error checking rules&quot;. Alternatively you can turn them off for individual cells in a worksheet, or ranges of cells, using the ignore_errors() method with a hashref of options and ranges like this:</p>

<pre>    $worksheet-&gt;ignore_errors({number_stored_as_text =&gt; 'A1:H50'});
    # Or for more than one option:
    $worksheet-&gt;ignore_errors({number_stored_as_text =&gt; 'A1:H50',
                               eval_error =&gt;            'A1:H50'});
</pre>
<p>The range can be a single cell, a range of cells, or multiple cells and ranges separated by spaces:</p>

<pre>    # Single cell.
    $worksheet-&gt;ignore_errors({eval_error =&gt; 'C6'});
    # Or a single range:
    $worksheet-&gt;ignore_errors({eval_error =&gt; 'C6:G8'});
    # Or multiple cells and ranges:
    $worksheet-&gt;ignore_errors({eval_error =&gt; 'C6 E6 G1:G20 J2:J6'});
</pre>
<p>Note: calling &quot;ignore_errors&quot; multiple times will overwrite the previous settings.</p>
<p>You can turn off warnings for an entire column by specifying the range from the first cell in the column to the last cell in the column:</p>

<pre>    $worksheet-&gt;ignore_errors({number_stored_as_text =&gt; 'A1:A1048576'});
</pre>
<p>Or for the entire worksheet by specifying the range from the first cell in the worksheet to the last cell in the worksheet:</p>

<pre>    $worksheet-&gt;ignore_errors({number_stored_as_text =&gt; 'A1:XFD1048576'});
</pre>
<p>The worksheet errors/warnings that can be ignored are:</p>
<ul> <li>&quot;number_stored_as_text&quot;: Turn off errors/warnings for numbers stores as text.</li> <li>&quot;eval_error&quot;: Turn off errors/warnings for formula errors (such as divide by zero).</li> <li>&quot;formula_differs&quot;: Turn off errors/warnings for formulas that differ from surrounding formulas.</li> <li>&quot;formula_range&quot;: Turn off errors/warnings for formulas that omit cells in a range.</li> <li>&quot;formula_unlocked&quot;: Turn off errors/warnings for unlocked cells that contain formulas.</li> <li>&quot;empty_cell_reference&quot;: Turn off errors/warnings for formulas that refer to empty cells.</li> <li>&quot;list_data_validation&quot;: Turn off errors/warnings for cells in a table that do not comply with applicable data validation rules.</li> <li>&quot;calculated_column&quot;: Turn off errors/warnings for cell formulas that differ from the column formula.</li> <li>&quot;two_digit_text_year&quot;: Turn off errors/warnings for formulas that contain a two digit text representation of a year.</li>
</ul> <h2>PAGE SET-UP METHODS</h2>
<p>Page set-up methods affect the way that a worksheet looks when it is printed. They control features such as page headers and footers and margins. These methods are really just standard worksheet methods. They are documented here in a separate section for the sake of clarity.</p>
<p>The following methods are available for page set-up:</p>

<pre>    set_landscape()
    set_portrait()
    set_page_view()
    set_pagebreak_view()
    set_paper()
    center_horizontally()
    center_vertically()
    set_margins()
    set_header()
    set_footer()
    repeat_rows()
    repeat_columns()
    hide_gridlines()
    print_row_col_headers()
    print_area()
    print_across()
    fit_to_pages()
    set_start_page()
    set_print_scale()
    print_black_and_white()
    set_h_pagebreaks()
    set_v_pagebreaks()
</pre>
<p>A common requirement when working with Excel::Writer::XLSX is to apply the same page set-up features to all of the worksheets in a workbook. To do this you can use the sheets() method of the &quot;workbook&quot; class to access the array of worksheets in a workbook:</p>

<pre>    for $worksheet ( $workbook-&gt;sheets() ) {
        $worksheet-&gt;set_landscape();
    }
</pre> <h3><b>set_landscape()</b></h3>
<p>This method is used to set the orientation of a worksheet's printed page to landscape:</p>

<pre>    $worksheet-&gt;set_landscape();    # Landscape mode
</pre> <h3><b>set_portrait()</b></h3>
<p>This method is used to set the orientation of a worksheet's printed page to portrait. The default worksheet orientation is portrait, so you won't generally need to call this method.</p>

<pre>    $worksheet-&gt;set_portrait();    # Portrait mode
</pre> <h3><b>set_page_view()</b></h3>
<p>This method is used to display the worksheet in &quot;Page View/Layout&quot; mode.</p>

<pre>    $worksheet-&gt;set_page_view();
</pre> <h3><b>set_pagebreak_view()</b></h3>
<p>This method is used to display the worksheet in &quot;Page Break Preview&quot; mode.</p>

<pre>    $worksheet-&gt;set_pagebreak_view();
</pre> <h3>set_paper( $index )</h3>
<p>This method is used to set the paper format for the printed output of a worksheet. The following paper styles are available:</p>

<pre>    Index   Paper format            Paper size
    =====   ============            ==========
      0     Printer default         -
      1     Letter                  8 1/2 x 11 in
      2     Letter Small            8 1/2 x 11 in
      3     Tabloid                 11 x 17 in
      4     Ledger                  17 x 11 in
      5     Legal                   8 1/2 x 14 in
      6     Statement               5 1/2 x 8 1/2 in
      7     Executive               7 1/4 x 10 1/2 in
      8     A3                      297 x 420 mm
      9     A4                      210 x 297 mm
     10     A4 Small                210 x 297 mm
     11     A5                      148 x 210 mm
     12     B4                      250 x 354 mm
     13     B5                      182 x 257 mm
     14     Folio                   8 1/2 x 13 in
     15     Quarto                  215 x 275 mm
     16     -                       10x14 in
     17     -                       11x17 in
     18     Note                    8 1/2 x 11 in
     19     Envelope  9             3 7/8 x 8 7/8
     20     Envelope 10             4 1/8 x 9 1/2
     21     Envelope 11             4 1/2 x 10 3/8
     22     Envelope 12             4 3/4 x 11
     23     Envelope 14             5 x 11 1/2
     24     C size sheet            -
     25     D size sheet            -
     26     E size sheet            -
     27     Envelope DL             110 x 220 mm
     28     Envelope C3             324 x 458 mm
     29     Envelope C4             229 x 324 mm
     30     Envelope C5             162 x 229 mm
     31     Envelope C6             114 x 162 mm
     32     Envelope C65            114 x 229 mm
     33     Envelope B4             250 x 353 mm
     34     Envelope B5             176 x 250 mm
     35     Envelope B6             176 x 125 mm
     36     Envelope                110 x 230 mm
     37     Monarch                 3.875 x 7.5 in
     38     Envelope                3 5/8 x 6 1/2 in
     39     Fanfold                 14 7/8 x 11 in
     40     German Std Fanfold      8 1/2 x 12 in
     41     German Legal Fanfold    8 1/2 x 13 in
</pre>
<p>Note, it is likely that not all of these paper types will be available to the end user since it will depend on the paper formats that the user's printer supports. Therefore, it is best to stick to standard paper types.</p>

<pre>    $worksheet-&gt;set_paper( 1 );    # US Letter
    $worksheet-&gt;set_paper( 9 );    # A4
</pre>
<p>If you do not specify a paper type the worksheet will print using the printer's default paper.</p> <h3><b>center_horizontally()</b></h3>
<p>Center the worksheet data horizontally between the margins on the printed page:</p>

<pre>    $worksheet-&gt;center_horizontally();
</pre> <h3><b>center_vertically()</b></h3>
<p>Center the worksheet data vertically between the margins on the printed page:</p>

<pre>    $worksheet-&gt;center_vertically();
</pre> <h3>set_margins( $inches )</h3>
<p>There are several methods available for setting the worksheet margins on the printed page:</p>

<pre>    set_margins()        # Set all margins to the same value
    set_margins_LR()     # Set left and right margins to the same value
    set_margins_TB()     # Set top and bottom margins to the same value
    set_margin_left();   # Set left margin
    set_margin_right();  # Set right margin
    set_margin_top();    # Set top margin
    set_margin_bottom(); # Set bottom margin
</pre>
<p>All of these methods take a distance in inches as a parameter. Note: 1 inch = 25.4mm. &quot;;-)&quot; The default left and right margin is 0.7 inch. The default top and bottom margin is 0.75 inch. Note, these defaults are different from the defaults used in the binary file format by Spreadsheet::WriteExcel.</p> <h3>set_header( $string, $margin )</h3>
<p>Headers and footers are generated using a $string which is a combination of plain text and control characters. The $margin parameter is optional.</p>
<p>The available control character are:</p>

<pre>    Control             Category            Description
    =======             ========            ===========
    &amp;L                  Justification       Left
    &amp;C                                      Center
    &amp;R                                      Right
    &amp;P                  Information         Page number
    &amp;N                                      Total number of pages
    &amp;D                                      Date
    &amp;T                                      Time
    &amp;F                                      File name
    &amp;A                                      Worksheet name
    &amp;Z                                      Workbook path
    &amp;fontsize           Font                Font size
    &amp;&quot;font,style&quot;                           Font name and style
    &amp;U                                      Single underline
    &amp;E                                      Double underline
    &amp;S                                      Strikethrough
    &amp;X                                      Superscript
    &amp;Y                                      Subscript
    &amp;[Picture]          Images              Image placeholder
    &amp;G                                      Same as &amp;[Picture]
    &amp;&amp;                  Miscellaneous       Literal ampersand &amp;
</pre>
<p>Text in headers and footers can be justified (aligned) to the left, center and right by prefixing the text with the control characters &amp;L, &amp;C and &amp;R.</p>
<p>For example (with ASCII art representation of the results):</p>

<pre>    $worksheet-&gt;set_header('&amp;LHello');
     ---------------------------------------------------------------
    |                                                               |
    | Hello                                                         |
    |                                                               |
    $worksheet-&gt;set_header('&amp;CHello');
     ---------------------------------------------------------------
    |                                                               |
    |                          Hello                                |
    |                                                               |
    $worksheet-&gt;set_header('&amp;RHello');
     ---------------------------------------------------------------
    |                                                               |
    |                                                         Hello |
    |                                                               |
</pre>
<p>For simple text, if you do not specify any justification the text will be centred. However, you must prefix the text with &amp;C if you specify a font name or any other formatting:</p>

<pre>    $worksheet-&gt;set_header('Hello');
     ---------------------------------------------------------------
    |                                                               |
    |                          Hello                                |
    |                                                               |
</pre>
<p>You can have text in each of the justification regions:</p>

<pre>    $worksheet-&gt;set_header('&amp;LCiao&amp;CBello&amp;RCielo');
     ---------------------------------------------------------------
    |                                                               |
    | Ciao                     Bello                          Cielo |
    |                                                               |
</pre>
<p>The information control characters act as variables that Excel will update as the workbook or worksheet changes. Times and dates are in the users default format:</p>

<pre>    $worksheet-&gt;set_header('&amp;CPage &amp;P of &amp;N');
     ---------------------------------------------------------------
    |                                                               |
    |                        Page 1 of 6                            |
    |                                                               |
    $worksheet-&gt;set_header('&amp;CUpdated at &amp;T');
     ---------------------------------------------------------------
    |                                                               |
    |                    Updated at 12:30 PM                        |
    |                                                               |
</pre>
<p>Images can be inserted using the options shown below. Each image must have a placeholder in header string using the &quot;&amp;[Picture]&quot; or &amp;G control characters:</p>

<pre>    $worksheet-&gt;set_header( '&amp;L&amp;G', 0.3, { image_left =&gt; 'logo.jpg' });
</pre>
<p>You can specify the font size of a section of the text by prefixing it with the control character &amp;n where &quot;n&quot; is the font size:</p>

<pre>    $worksheet1-&gt;set_header( '&amp;C&amp;30Hello Big' );
    $worksheet2-&gt;set_header( '&amp;C&amp;10Hello Small' );
</pre>
<p>You can specify the font of a section of the text by prefixing it with the control sequence &quot;&amp;&quot;font,style&quot;&quot; where &quot;fontname&quot; is a font name such as &quot;Courier New&quot; or &quot;Times New Roman&quot; and &quot;style&quot; is one of the standard Windows font descriptions: &quot;Regular&quot;, &quot;Italic&quot;, &quot;Bold&quot; or &quot;Bold Italic&quot;:</p>

<pre>    $worksheet1-&gt;set_header( '&amp;C&amp;&quot;Courier New,Italic&quot;Hello' );
    $worksheet2-&gt;set_header( '&amp;C&amp;&quot;Courier New,Bold Italic&quot;Hello' );
    $worksheet3-&gt;set_header( '&amp;C&amp;&quot;Times New Roman,Regular&quot;Hello' );
</pre>
<p>It is possible to combine all of these features together to create sophisticated headers and footers. As an aid to setting up complicated headers and footers you can record a page set-up as a macro in Excel and look at the format strings that VBA produces. Remember however that VBA uses two double quotes &quot;&quot; to indicate a single double quote. For the last example above the equivalent VBA code looks like this:</p>

<pre>    .LeftHeader   = &quot;&quot;
    .CenterHeader = &quot;&amp;&quot;&quot;Times New Roman,Regular&quot;&quot;Hello&quot;
    .RightHeader  = &quot;&quot;
</pre>
<p>To include a single literal ampersand &quot;&amp;&quot; in a header or footer you should use a double ampersand &quot;&amp;&amp;&quot;:</p>

<pre>    $worksheet1-&gt;set_header('&amp;CCuriouser &amp;&amp; Curiouser - Attorneys at Law');
</pre>
<p>As stated above the margin parameter is optional. As with the other margins the value should be in inches. The default header and footer margin is 0.3 inch. Note, the default margin is different from the default used in the binary file format by Spreadsheet::WriteExcel. The header and footer margin size can be set as follows:</p>

<pre>    $worksheet-&gt;set_header( '&amp;CHello', 0.75 );
</pre>
<p>The header and footer margins are independent of the top and bottom margins.</p>
<p>The available options are:</p>
<ul> <li>&quot;image_left&quot; The path to the image. Requires a &amp;G or &quot;&amp;[Picture]&quot; placeholder.</li> <li>&quot;image_center&quot; Same as above.</li> <li>&quot;image_right&quot; Same as above.</li> <li>&quot;scale_with_doc&quot; Scale header with document. Defaults to true.</li> <li>&quot;align_with_margins&quot; Align header to margins. Defaults to true.</li>
</ul>
<p>The image options must have an accompanying &quot;&amp;[Picture]&quot; or &amp;G control character in the header string:</p>

<pre>    $worksheet-&gt;set_header(
        '&amp;L&amp;[Picture]&amp;C&amp;[Picture]&amp;R&amp;[Picture]',
        undef, # If you don't want to change the margin.
        {
            image_left   =&gt; 'red.jpg',
            image_center =&gt; 'blue.jpg',
            image_right  =&gt; 'yellow.jpg'
        }
      );
</pre>
<p>Note, the header or footer string must be less than 255 characters. Strings longer than this will not be written and a warning will be generated.</p>
<p>The set_header() method can also handle Unicode strings in &quot;UTF-8&quot; format.</p>

<pre>    $worksheet-&gt;set_header( &quot;&amp;C\x{263a}&quot; )
</pre>
<p>See, also the &quot;headers.pl&quot; program in the &quot;examples&quot; directory of the distribution.</p> <h3>set_footer( $string, $margin )</h3>
<p>The syntax of the set_footer() method is the same as set_header(), see above.</p> <h3>repeat_rows( $first_row, $last_row )</h3>
<p>Set the number of rows to repeat at the top of each printed page.</p>
<p>For large Excel documents it is often desirable to have the first row or rows of the worksheet print out at the top of each page. This can be achieved by using the repeat_rows() method. The parameters $first_row and $last_row are zero based. The $last_row parameter is optional if you only wish to specify one row:</p>

<pre>    $worksheet1-&gt;repeat_rows( 0 );    # Repeat the first row
    $worksheet2-&gt;repeat_rows( 0, 1 ); # Repeat the first two rows
</pre> <h3>repeat_columns( $first_col, $last_col )</h3>
<p>Set the columns to repeat at the left hand side of each printed page.</p>
<p>For large Excel documents it is often desirable to have the first column or columns of the worksheet print out at the left hand side of each page. This can be achieved by using the repeat_columns() method. The parameters $first_column and $last_column are zero based. The $last_column parameter is optional if you only wish to specify one column. You can also specify the columns using A1 column notation, see the note about &quot;Cell notation&quot;.</p>

<pre>    $worksheet1-&gt;repeat_columns( 0 );        # Repeat the first column
    $worksheet2-&gt;repeat_columns( 0, 1 );     # Repeat the first two columns
    $worksheet3-&gt;repeat_columns( 'A:A' );    # Repeat the first column
    $worksheet4-&gt;repeat_columns( 'A:B' );    # Repeat the first two columns
</pre> <h3>hide_gridlines( $option )</h3>
<p>This method is used to hide the gridlines on the screen and printed page. Gridlines are the lines that divide the cells on a worksheet. Screen and printed gridlines are turned on by default in an Excel worksheet. If you have defined your own cell borders you may wish to hide the default gridlines.</p>

<pre>    $worksheet-&gt;hide_gridlines();
</pre>
<p>The following values of $option are valid:</p>

<pre>    0 : Don't hide gridlines
    1 : Hide printed gridlines only
    2 : Hide screen and printed gridlines
</pre>
<p>If you don't supply an argument or use &quot;undef&quot; the default option is 1, i.e. only the printed gridlines are hidden.</p> <h3><b>print_row_col_headers()</b></h3>
<p>Set the option to print the row and column headers on the printed page.</p>
<p>An Excel worksheet looks something like the following;</p>

<pre>     ------------------------------------------
    |   |   A   |   B   |   C   |   D   |  ...
     ------------------------------------------
    | 1 |       |       |       |       |  ...
    | 2 |       |       |       |       |  ...
    | 3 |       |       |       |       |  ...
    | 4 |       |       |       |       |  ...
    |...|  ...  |  ...  |  ...  |  ...  |  ...
</pre>
<p>The headers are the letters and numbers at the top and the left of the worksheet. Since these headers serve mainly as a indication of position on the worksheet they generally do not appear on the printed page. If you wish to have them printed you can use the print_row_col_headers() method:</p>

<pre>    $worksheet-&gt;print_row_col_headers();
</pre>
<p>Do not confuse these headers with page headers as described in the set_header() section above.</p> <h3><b>hide_row_col_headers()</b></h3>
<p>Similar to print_row_col_headers() above but set the option to hide the row and column headers within Excel so that they aren't visible to the user:</p>

<pre>    $worksheet-&gt;hide_row_col_headers();
</pre> <h3>print_area( $first_row, $first_col, $last_row, $last_col )</h3>
<p>This method is used to specify the area of the worksheet that will be printed. All four parameters must be specified. You can also use A1 notation, see the note about &quot;Cell notation&quot;.</p>

<pre>    $worksheet1-&gt;print_area( 'A1:H20' );    # Cells A1 to H20
    $worksheet2-&gt;print_area( 0, 0, 19, 7 ); # The same
    $worksheet2-&gt;print_area( 'A:H' );       # Columns A to H if rows have data
</pre> <h3><b>print_across()</b></h3>
<p>The &quot;print_across&quot; method is used to change the default print direction. This is referred to by Excel as the sheet &quot;page order&quot;.</p>

<pre>    $worksheet-&gt;print_across();
</pre>
<p>The default page order is shown below for a worksheet that extends over 4 pages. The order is called &quot;down then across&quot;:</p>

<pre>    [1] [3]
    [2] [4]
</pre>
<p>However, by using the &quot;print_across&quot; method the print order will be changed to &quot;across then down&quot;:</p>

<pre>    [1] [2]
    [3] [4]
</pre> <h3>fit_to_pages( $width, $height )</h3>
<p>The fit_to_pages() method is used to fit the printed area to a specific number of pages both vertically and horizontally. If the printed area exceeds the specified number of pages it will be scaled down to fit. This guarantees that the printed area will always appear on the specified number of pages even if the page size or margins change.</p>

<pre>    $worksheet1-&gt;fit_to_pages( 1, 1 );    # Fit to 1x1 pages
    $worksheet2-&gt;fit_to_pages( 2, 1 );    # Fit to 2x1 pages
    $worksheet3-&gt;fit_to_pages( 1, 2 );    # Fit to 1x2 pages
</pre>
<p>The print area can be defined using the print_area() method as described above.</p>
<p>A common requirement is to fit the printed output to <i>n</i> pages wide but have the height be as long as necessary. To achieve this set the $height to zero:</p>

<pre>    $worksheet1-&gt;fit_to_pages( 1, 0 );    # 1 page wide and as long as necessary
</pre>
<p>Note that although it is valid to use both fit_to_pages() and set_print_scale() on the same worksheet only one of these options can be active at a time. The last method call made will set the active option.</p>
<p>Note that fit_to_pages() will override any manual page breaks that are defined in the worksheet.</p>
<p>Note: When using fit_to_pages() it may also be required to set the printer paper size using set_paper() or else Excel will default to &quot;US Letter&quot;.</p> <h3>set_start_page( $start_page )</h3>
<p>The set_start_page() method is used to set the number of the starting page when the worksheet is printed out. The default value is 1.</p>

<pre>    $worksheet-&gt;set_start_page( 2 );
</pre> <h3>set_print_scale( $scale )</h3>
<p>Set the scale factor of the printed page. Scale factors in the range &quot;10 &lt;= $scale &lt;= 400&quot; are valid:</p>

<pre>    $worksheet1-&gt;set_print_scale( 50 );
    $worksheet2-&gt;set_print_scale( 75 );
    $worksheet3-&gt;set_print_scale( 300 );
    $worksheet4-&gt;set_print_scale( 400 );
</pre>
<p>The default scale factor is 100. Note, set_print_scale() does not affect the scale of the visible page in Excel. For that you should use set_zoom().</p>
<p>Note also that although it is valid to use both fit_to_pages() and set_print_scale() on the same worksheet only one of these options can be active at a time. The last method call made will set the active option.</p> <h3><b>print_black_and_white()</b></h3>
<p>Set the option to print the worksheet in black and white:</p>

<pre>    $worksheet-&gt;print_black_and_white();
</pre> <h3>set_h_pagebreaks( @breaks )</h3>
<p>Add horizontal page breaks to a worksheet. A page break causes all the data that follows it to be printed on the next page. Horizontal page breaks act between rows. To create a page break between rows 20 and 21 you must specify the break at row 21. However in zero index notation this is actually row 20. So you can pretend for a small while that you are using 1 index notation:</p>

<pre>    $worksheet1-&gt;set_h_pagebreaks( 20 );    # Break between row 20 and 21
</pre>
<p>The set_h_pagebreaks() method will accept a list of page breaks and you can call it more than once:</p>

<pre>    $worksheet2-&gt;set_h_pagebreaks( 20,  40,  60,  80,  100 );    # Add breaks
    $worksheet2-&gt;set_h_pagebreaks( 120, 140, 160, 180, 200 );    # Add some more
</pre>
<p>Note: If you specify the &quot;fit to page&quot; option via the fit_to_pages() method it will override all manual page breaks.</p>
<p>There is a silent limitation of about 1000 horizontal page breaks per worksheet in line with an Excel internal limitation.</p> <h3>set_v_pagebreaks( @breaks )</h3>
<p>Add vertical page breaks to a worksheet. A page break causes all the data that follows it to be printed on the next page. Vertical page breaks act between columns. To create a page break between columns 20 and 21 you must specify the break at column 21. However in zero index notation this is actually column 20. So you can pretend for a small while that you are using 1 index notation:</p>

<pre>    $worksheet1-&gt;set_v_pagebreaks(20); # Break between column 20 and 21
</pre>
<p>The set_v_pagebreaks() method will accept a list of page breaks and you can call it more than once:</p>

<pre>    $worksheet2-&gt;set_v_pagebreaks( 20,  40,  60,  80,  100 );    # Add breaks
    $worksheet2-&gt;set_v_pagebreaks( 120, 140, 160, 180, 200 );    # Add some more
</pre>
<p>Note: If you specify the &quot;fit to page&quot; option via the fit_to_pages() method it will override all manual page breaks.</p> <h2>CELL FORMATTING</h2>
<p>This section describes the methods and properties that are available for formatting cells in Excel. The properties of a cell that can be formatted include: fonts, colours, patterns, borders, alignment and number formatting.</p> <h3>Creating and using a Format object</h3>
<p>Cell formatting is defined through a Format object. Format objects are created by calling the workbook add_format() method as follows:</p>

<pre>    my $format1 = $workbook-&gt;add_format();            # Set properties later
    my $format2 = $workbook-&gt;add_format( %props );    # Set at creation
</pre>
<p>The format object holds all the formatting properties that can be applied to a cell, a row or a column. The process of setting these properties is discussed in the next section.</p>
<p>Once a Format object has been constructed and its properties have been set it can be passed as an argument to the worksheet &quot;write&quot; methods as follows:</p>

<pre>    $worksheet-&gt;write( 0, 0, 'One', $format );
    $worksheet-&gt;write_string( 1, 0, 'Two', $format );
    $worksheet-&gt;write_number( 2, 0, 3, $format );
    $worksheet-&gt;write_blank( 3, 0, $format );
</pre>
<p>Formats can also be passed to the worksheet set_row() and set_column() methods to define the default property for a row or column.</p>

<pre>    $worksheet-&gt;set_row( 0, 15, $format );
    $worksheet-&gt;set_column( 0, 0, 15, $format );
</pre> <h3>Format methods and Format properties</h3>
<p>The following table shows the Excel format categories, the formatting properties that can be applied and the equivalent object method:</p>

<pre>    Category   Description       Property        Method Name
    --------   -----------       --------        -----------
    Font       Font type         font            set_font()
               Font size         size            set_size()
               Font color        color           set_color()
               Bold              bold            set_bold()
               Italic            italic          set_italic()
               Underline         underline       set_underline()
               Strikeout         font_strikeout  set_font_strikeout()
               Super/Subscript   font_script     set_font_script()
               Outline           font_outline    set_font_outline()
               Shadow            font_shadow     set_font_shadow()
    Number     Numeric format    num_format      set_num_format()
    Protection Lock cells        locked          set_locked()
               Hide formulas     hidden          set_hidden()
    Alignment  Horizontal align  align           set_align()
               Vertical align    valign          set_align()
               Rotation          rotation        set_rotation()
               Text wrap         text_wrap       set_text_wrap()
               Justify last      text_justlast   set_text_justlast()
               Center across     center_across   set_center_across()
               Indentation       indent          set_indent()
               Shrink to fit     shrink          set_shrink()
    Pattern    Cell pattern      pattern         set_pattern()
               Background color  bg_color        set_bg_color()
               Foreground color  fg_color        set_fg_color()
    Border     Cell border       border          set_border()
               Bottom border     bottom          set_bottom()
               Top border        top             set_top()
               Left border       left            set_left()
               Right border      right           set_right()
               Border color      border_color    set_border_color()
               Bottom color      bottom_color    set_bottom_color()
               Top color         top_color       set_top_color()
               Left color        left_color      set_left_color()
               Right color       right_color     set_right_color()
               Diagonal type     diag_type       set_diag_type()
               Diagonal border   diag_border     set_diag_border()
               Diagonal color    diag_color      set_diag_color()
</pre>
<p>There are two ways of setting Format properties: by using the object method interface or by setting the property directly. For example, a typical use of the method interface would be as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color( 'red' );
</pre>
<p>By comparison the properties can be set directly by passing a hash of properties to the Format constructor:</p>

<pre>    my $format = $workbook-&gt;add_format( bold =&gt; 1, color =&gt; 'red' );
</pre>
<p>or after the Format has been constructed by means of the set_format_properties() method as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_format_properties( bold =&gt; 1, color =&gt; 'red' );
</pre>
<p>You can also store the properties in one or more named hashes and pass them to the required method:</p>

<pre>    my %font = (
        font  =&gt; 'Calibri',
        size  =&gt; 12,
        color =&gt; 'blue',
        bold  =&gt; 1,
    );
    my %shading = (
        bg_color =&gt; 'green',
        pattern  =&gt; 1,
    );
    my $format1 = $workbook-&gt;add_format( %font );            # Font only
    my $format2 = $workbook-&gt;add_format( %font, %shading );  # Font and shading
</pre>
<p>The provision of two ways of setting properties might lead you to wonder which is the best way. The method mechanism may be better if you prefer setting properties via method calls (which the author did when the code was first written) otherwise passing properties to the constructor has proved to be a little more flexible and self documenting in practice. An additional advantage of working with property hashes is that it allows you to share formatting between workbook objects as shown in the example above.</p>
<p>The Perl/Tk style of adding properties is also supported:</p>

<pre>    my %font = (
        -font  =&gt; 'Calibri',
        -size  =&gt; 12,
        -color =&gt; 'blue',
        -bold  =&gt; 1,
    );
</pre> <h3>Working with formats</h3>
<p>The default format is Calibri 11 with all other properties off.</p>
<p>Each unique format in Excel::Writer::XLSX must have a corresponding Format object. It isn't possible to use a Format with a <b>write()</b> method and then redefine the Format for use at a later stage. This is because a Format is applied to a cell not in its current state but in its final state. Consider the following example:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color( 'red' );
    $worksheet-&gt;write( 'A1', 'Cell A1', $format );
    $format-&gt;set_color( 'green' );
    $worksheet-&gt;write( 'B1', 'Cell B1', $format );
</pre>
<p>Cell A1 is assigned the Format $format which is initially set to the colour red. However, the colour is subsequently set to green. When Excel displays Cell A1 it will display the final state of the Format which in this case will be the colour green.</p>
<p>In general a method call without an argument will turn a property on, for example:</p>

<pre>    my $format1 = $workbook-&gt;add_format();
    $format1-&gt;set_bold();       # Turns bold on
    $format1-&gt;set_bold( 1 );    # Also turns bold on
    $format1-&gt;set_bold( 0 );    # Turns bold off
</pre> <h2>FORMAT METHODS</h2>
<p>The Format object methods are described in more detail in the following sections. In addition, there is a Perl program called &quot;formats.pl&quot; in the &quot;examples&quot; directory of the WriteExcel distribution. This program creates an Excel workbook called &quot;formats.xlsx&quot; which contains examples of almost all the format types.</p>
<p>The following Format methods are available:</p>

<pre>    set_font()
    set_size()
    set_color()
    set_bold()
    set_italic()
    set_underline()
    set_font_strikeout()
    set_font_script()
    set_font_outline()
    set_font_shadow()
    set_num_format()
    set_locked()
    set_hidden()
    set_align()
    set_rotation()
    set_text_wrap()
    set_text_justlast()
    set_center_across()
    set_indent()
    set_shrink()
    set_pattern()
    set_bg_color()
    set_fg_color()
    set_border()
    set_bottom()
    set_top()
    set_left()
    set_right()
    set_border_color()
    set_bottom_color()
    set_top_color()
    set_left_color()
    set_right_color()
    set_diag_type()
    set_diag_border()
    set_diag_color()
</pre>
<p>The above methods can also be applied directly as properties. For example &quot;$format-&gt;set_bold()&quot; is equivalent to &quot;$workbook-&gt;add_format(bold =&gt; 1)&quot;.</p> <h3>set_format_properties( %properties )</h3>
<p>The properties of an existing Format object can be also be set by means of set_format_properties():</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_format_properties( bold =&gt; 1, color =&gt; 'red' );
</pre>
<p>However, this method is here mainly for legacy reasons. It is preferable to set the properties in the format constructor:</p>

<pre>    my $format = $workbook-&gt;add_format( bold =&gt; 1, color =&gt; 'red' );
</pre> <h3>set_font( $fontname )</h3>
<pre>    Default state:      Font is Calibri
    Default action:     None
    Valid args:         Any valid font name
</pre>
<p>Specify the font used:</p>

<pre>    $format-&gt;set_font('Times New Roman');
</pre>
<p>Excel can only display fonts that are installed on the system that it is running on. Therefore it is best to use the fonts that come as standard such as 'Calibri', 'Times New Roman' and 'Courier New'. See also the Fonts worksheet created by formats.pl</p> <h3><b>set_size()</b></h3>
<pre>    Default state:      Font size is 10
    Default action:     Set font size to 1
    Valid args:         Integer values from 1 to as big as your screen.
</pre>
<p>Set the font size. Excel adjusts the height of a row to accommodate the largest font size in the row. You can also explicitly specify the height of a row using the <b>set_row()</b> worksheet method.</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_size( 30 );
</pre> <h3><b>set_color()</b></h3>
<pre>    Default state:      Excels default color, usually black
    Default action:     Set the default color
    Valid args:         Html RGB strings like &quot;#FF0000&quot; or the following shortcut strings:
                        'black'
                        'blue'
                        'brown'
                        'cyan'
                        'gray'
                        'green'
                        'lime'
                        'magenta'
                        'navy'
                        'orange'
                        'pink'
                        'purple'
                        'red'
                        'silver'
                        'white'
                        'yellow'
</pre>
<p>Set the font colour. The set_color() method is used as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_color( 'red' );
    $worksheet-&gt;write( 0, 0, 'wheelbarrow', $format );
</pre>
<p>Note: The set_color() method is used to set the colour of the font in a cell. To set the colour of a cell use the set_bg_color() and set_pattern() methods.</p>
<p>For additional examples see the 'Named colors' and 'Standard colors' worksheets created by formats.pl in the examples directory.</p>
<p>See also &quot;WORKING WITH COLOURS&quot;.</p> <h3><b>set_bold()</b></h3>
<pre>    Default state:      bold is off
    Default action:     Turn bold on
    Valid args:         0, 1
</pre>
<p>Set the bold property of the font:</p>

<pre>    $format-&gt;set_bold();  # Turn bold on
</pre> <h3><b>set_italic()</b></h3>
<pre>    Default state:      Italic is off
    Default action:     Turn italic on
    Valid args:         0, 1
</pre>
<p>Set the italic property of the font:</p>

<pre>    $format-&gt;set_italic();  # Turn italic on
</pre> <h3><b>set_underline()</b></h3>
<pre>    Default state:      Underline is off
    Default action:     Turn on single underline
    Valid args:         0  = No underline
                        1  = Single underline
                        2  = Double underline
                        33 = Single accounting underline
                        34 = Double accounting underline
</pre>
<p>Set the underline property of the font.</p>

<pre>    $format-&gt;set_underline();   # Single underline
</pre> <h3><b>set_font_strikeout()</b></h3>
<pre>    Default state:      Strikeout is off
    Default action:     Turn strikeout on
    Valid args:         0, 1
</pre>
<p>Set the strikeout property of the font.</p> <h3><b>set_font_script()</b></h3>
<pre>    Default state:      Super/Subscript is off
    Default action:     Turn Superscript on
    Valid args:         0  = Normal
                        1  = Superscript
                        2  = Subscript
</pre>
<p>Set the superscript/subscript property of the font.</p> <h3><b>set_font_outline()</b></h3>
<pre>    Default state:      Outline is off
    Default action:     Turn outline on
    Valid args:         0, 1
</pre>
<p>Macintosh only.</p> <h3><b>set_font_shadow()</b></h3>
<pre>    Default state:      Shadow is off
    Default action:     Turn shadow on
    Valid args:         0, 1
</pre>
<p>Macintosh only.</p> <h3><b>set_num_format()</b></h3>
<pre>    Default state:      General format
    Default action:     Format index 1
    Valid args:         See the following table
</pre>
<p>This method is used to define the numerical format of a number in Excel. It controls whether a number is displayed as an integer, a floating point number, a date, a currency value or some other user defined format.</p>
<p>The numerical format of a cell can be specified by using a format string or an index to one of Excel's built-in formats:</p>

<pre>    my $format1 = $workbook-&gt;add_format();
    my $format2 = $workbook-&gt;add_format();
    $format1-&gt;set_num_format( 'd mmm yyyy' );    # Format string
    $format2-&gt;set_num_format( 0x0f );            # Format index
    $worksheet-&gt;write( 0, 0, 36892.521, $format1 );    # 1 Jan 2001
    $worksheet-&gt;write( 0, 0, 36892.521, $format2 );    # 1-Jan-01
</pre>
<p>Using format strings you can define very sophisticated formatting of numbers.</p>

<pre>    $format01-&gt;set_num_format( '0.000' );
    $worksheet-&gt;write( 0, 0, 3.1415926, $format01 );    # 3.142
    $format02-&gt;set_num_format( '#,##0' );
    $worksheet-&gt;write( 1, 0, 1234.56, $format02 );      # 1,235
    $format03-&gt;set_num_format( '#,##0.00' );
    $worksheet-&gt;write( 2, 0, 1234.56, $format03 );      # 1,234.56
    $format04-&gt;set_num_format( '$0.00' );
    $worksheet-&gt;write( 3, 0, 49.99, $format04 );        # $49.99
    # Note you can use other currency symbols such as the pound or yen as well.
    # Other currencies may require the use of Unicode.
    $format07-&gt;set_num_format( 'mm/dd/yy' );
    $worksheet-&gt;write( 6, 0, 36892.521, $format07 );    # 01/01/01
    $format08-&gt;set_num_format( 'mmm d yyyy' );
    $worksheet-&gt;write( 7, 0, 36892.521, $format08 );    # Jan 1 2001
    $format09-&gt;set_num_format( 'd mmmm yyyy' );
    $worksheet-&gt;write( 8, 0, 36892.521, $format09 );    # 1 January 2001
    $format10-&gt;set_num_format( 'dd/mm/yyyy hh:mm AM/PM' );
    $worksheet-&gt;write( 9, 0, 36892.521, $format10 );    # 01/01/2001 12:30 PM
    $format11-&gt;set_num_format( '0 &quot;dollar and&quot; .00 &quot;cents&quot;' );
    $worksheet-&gt;write( 10, 0, 1.87, $format11 );        # 1 dollar and .87 cents
    # Conditional numerical formatting.
    $format12-&gt;set_num_format( '[Green]General;[Red]-General;General' );
    $worksheet-&gt;write( 11, 0, 123, $format12 );         # &gt; 0 Green
    $worksheet-&gt;write( 12, 0, -45, $format12 );         # &lt; 0 Red
    $worksheet-&gt;write( 13, 0, 0,   $format12 );         # = 0 Default colour
    # Zip code
    $format13-&gt;set_num_format( '00000' );
    $worksheet-&gt;write( 14, 0, '01209', $format13 );
</pre>
<p>The number system used for dates is described in &quot;DATES AND TIME IN EXCEL&quot;.</p>
<p>The colour format should have one of the following values:</p>

<pre>    [Black] [Blue] [Cyan] [Green] [Magenta] [Red] [White] [Yellow]
</pre>
<p>Alternatively you can specify the colour based on a colour index as follows: &quot;[Color n]&quot;, where n is a standard Excel colour index - 7. See the 'Standard colors' worksheet created by formats.pl.</p>
<p>For more information refer to the documentation on formatting in the &quot;docs&quot; directory of the Excel::Writer::XLSX distro, the Excel on-line help or &lt;http://office.microsoft.com/en-gb/assistance/HP051995001033.aspx&gt;.</p>
<p>You should ensure that the format string is valid in Excel prior to using it in WriteExcel.</p>
<p>Excel's built-in formats are shown in the following table:</p>

<pre>    Index   Index   Format String
    0       0x00    General
    1       0x01    0
    2       0x02    0.00
    3       0x03    #,##0
    4       0x04    #,##0.00
    5       0x05    ($#,##0_);($#,##0)
    6       0x06    ($#,##0_);[Red]($#,##0)
    7       0x07    ($#,##0.00_);($#,##0.00)
    8       0x08    ($#,##0.00_);[Red]($#,##0.00)
    9       0x09    0%
    10      0x0a    0.00%
    11      0x0b    0.00E+00
    12      0x0c    # ?/?
    13      0x0d    # ??/??
    14      0x0e    m/d/yy
    15      0x0f    d-mmm-yy
    16      0x10    d-mmm
    17      0x11    mmm-yy
    18      0x12    h:mm AM/PM
    19      0x13    h:mm:ss AM/PM
    20      0x14    h:mm
    21      0x15    h:mm:ss
    22      0x16    m/d/yy h:mm
    ..      ....    ...........
    37      0x25    (#,##0_);(#,##0)
    38      0x26    (#,##0_);[Red](#,##0)
    39      0x27    (#,##0.00_);(#,##0.00)
    40      0x28    (#,##0.00_);[Red](#,##0.00)
    41      0x29    _(* #,##0_);_(* (#,##0);_(* &quot;-&quot;_);_(@_)
    42      0x2a    _($* #,##0_);_($* (#,##0);_($* &quot;-&quot;_);_(@_)
    43      0x2b    _(* #,##0.00_);_(* (#,##0.00);_(* &quot;-&quot;??_);_(@_)
    44      0x2c    _($* #,##0.00_);_($* (#,##0.00);_($* &quot;-&quot;??_);_(@_)
    45      0x2d    mm:ss
    46      0x2e    [h]:mm:ss
    47      0x2f    mm:ss.0
    48      0x30    ##0.0E+0
    49      0x31    @
</pre>
<p>For examples of these formatting codes see the 'Numerical formats' worksheet created by formats.pl. See also the number_formats1.html and the number_formats2.html documents in the &quot;docs&quot; directory of the distro.</p>
<p>Note 1. Numeric formats 23 to 36 are not documented by Microsoft and may differ in international versions.</p>
<p>Note 2. The built-in formats are localised according to the locale settings (regional settings on Windows) of the user when opening the file in Excel:</p>
<ul> <li>The dot appears as the defined local decimal separator.</li> <li>The comma appears as the defined local digit groups separator.</li> <li>The dollar sign appears as the defined local currency symbol.</li> <li>The date, time and duration formats appear as the local equivalent date or time format.</li>
</ul> <h3><b>set_locked()</b></h3>
<pre>    Default state:      Cell locking is on
    Default action:     Turn locking on
    Valid args:         0, 1
</pre>
<p>This property can be used to prevent modification of a cells contents. Following Excel's convention, cell locking is turned on by default. However, it only has an effect if the worksheet has been protected, see the worksheet protect() method.</p>

<pre>    my $locked = $workbook-&gt;add_format();
    $locked-&gt;set_locked( 1 );    # A non-op
    my $unlocked = $workbook-&gt;add_format();
    $unlocked-&gt;set_locked( 0 );
    # Enable worksheet protection
    $worksheet-&gt;protect();
    # This cell cannot be edited.
    $worksheet-&gt;write( 'A1', '=1+2', $locked );
    # This cell can be edited.
    $worksheet-&gt;write( 'A2', '=1+2', $unlocked );
</pre>
<p>Note: This offers weak protection even with a password, see the note in relation to the protect() method.</p> <h3><b>set_hidden()</b></h3>
<pre>    Default state:      Formula hiding is off
    Default action:     Turn hiding on
    Valid args:         0, 1
</pre>
<p>This property is used to hide a formula while still displaying its result. This is generally used to hide complex calculations from end users who are only interested in the result. It only has an effect if the worksheet has been protected, see the worksheet protect() method.</p>

<pre>    my $hidden = $workbook-&gt;add_format();
    $hidden-&gt;set_hidden();
    # Enable worksheet protection
    $worksheet-&gt;protect();
    # The formula in this cell isn't visible
    $worksheet-&gt;write( 'A1', '=1+2', $hidden );
</pre>
<p>Note: This offers weak protection even with a password, see the note in relation to the protect() method.</p> <h3><b>set_align()</b></h3>
<pre>    Default state:      Alignment is off
    Default action:     Left alignment
    Valid args:         'left'              Horizontal
                        'center'
                        'right'
                        'fill'
                        'justify'
                        'center_across'
                        'top'               Vertical
                        'vcenter'
                        'bottom'
                        'vjustify'
</pre>
<p>This method is used to set the horizontal and vertical text alignment within a cell. Vertical and horizontal alignments can be combined. The method is used as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_align( 'center' );
    $format-&gt;set_align( 'vcenter' );
    $worksheet-&gt;set_row( 0, 30 );
    $worksheet-&gt;write( 0, 0, 'X', $format );
</pre>
<p>Text can be aligned across two or more adjacent cells using the &quot;center_across&quot; property. However, for genuine merged cells it is better to use the merge_range() worksheet method.</p>
<p>The &quot;vjustify&quot; (vertical justify) option can be used to provide automatic text wrapping in a cell. The height of the cell will be adjusted to accommodate the wrapped text. To specify where the text wraps use the set_text_wrap() method.</p>
<p>For further examples see the 'Alignment' worksheet created by formats.pl.</p> <h3><b>set_center_across()</b></h3>
<pre>    Default state:      Center across selection is off
    Default action:     Turn center across on
    Valid args:         1
</pre>
<p>Text can be aligned across two or more adjacent cells using the set_center_across() method. This is an alias for the set_align('center_across') method call.</p>
<p>Only one cell should contain the text, the other cells should be blank:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_center_across();
    $worksheet-&gt;write( 1, 1, 'Center across selection', $format );
    $worksheet-&gt;write_blank( 1, 2, $format );
</pre>
<p>See also the &quot;merge1.pl&quot; to &quot;merge6.pl&quot; programs in the &quot;examples&quot; directory and the merge_range() method.</p> <h3><b>set_text_wrap()</b></h3>
<pre>    Default state:      Text wrap is off
    Default action:     Turn text wrap on
    Valid args:         0, 1
</pre>
<p>Here is an example using the text wrap property, the escape character &quot;\n&quot; is used to indicate the end of line:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_text_wrap();
    $worksheet-&gt;write( 0, 0, &quot;It's\na bum\nwrap&quot;, $format );
</pre>
<p>Excel will adjust the height of the row to accommodate the wrapped text. A similar effect can be obtained without newlines using the set_align('vjustify') method. See the &quot;textwrap.pl&quot; program in the &quot;examples&quot; directory.</p> <h3><b>set_rotation()</b></h3>
<pre>    Default state:      Text rotation is off
    Default action:     None
    Valid args:         Integers in the range -90 to 90 and 270
</pre>
<p>Set the rotation of the text in a cell. The rotation can be any angle in the range -90 to 90 degrees.</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_rotation( 30 );
    $worksheet-&gt;write( 0, 0, 'This text is rotated', $format );
</pre>
<p>The angle 270 is also supported. This indicates text where the letters run from top to bottom.</p> <h3><b>set_indent()</b></h3>
<pre>    Default state:      Text indentation is off
    Default action:     Indent text 1 level
    Valid args:         Positive integers
</pre>
<p>This method can be used to indent text. The argument, which should be an integer, is taken as the level of indentation:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_indent( 2 );
    $worksheet-&gt;write( 0, 0, 'This text is indented', $format );
</pre>
<p>Indentation is a horizontal alignment property. It will override any other horizontal properties but it can be used in conjunction with vertical properties.</p> <h3><b>set_shrink()</b></h3>
<pre>    Default state:      Text shrinking is off
    Default action:     Turn &quot;shrink to fit&quot; on
    Valid args:         1
</pre>
<p>This method can be used to shrink text so that it fits in a cell.</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_shrink();
    $worksheet-&gt;write( 0, 0, 'Honey, I shrunk the text!', $format );
</pre> <h3><b>set_text_justlast()</b></h3>
<pre>    Default state:      Justify last is off
    Default action:     Turn justify last on
    Valid args:         0, 1
</pre>
<p>Only applies to Far Eastern versions of Excel.</p> <h3><b>set_pattern()</b></h3>
<pre>    Default state:      Pattern is off
    Default action:     Solid fill is on
    Valid args:         0 .. 18
</pre>
<p>Set the background pattern of a cell.</p>
<p>Examples of the available patterns are shown in the 'Patterns' worksheet created by formats.pl. However, it is unlikely that you will ever need anything other than Pattern 1 which is a solid fill of the background color.</p> <h3><b>set_bg_color()</b></h3>
<pre>    Default state:      Color is off
    Default action:     Solid fill.
    Valid args:         See set_color()
</pre>
<p>The set_bg_color() method can be used to set the background colour of a pattern. Patterns are defined via the set_pattern() method. If a pattern hasn't been defined then a solid fill pattern is used as the default.</p>
<p>Here is an example of how to set up a solid fill in a cell:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_pattern();    # This is optional when using a solid fill
    $format-&gt;set_bg_color( 'green' );
    $worksheet-&gt;write( 'A1', 'Ray', $format );
</pre>
<p>For further examples see the 'Patterns' worksheet created by formats.pl.</p> <h3><b>set_fg_color()</b></h3>
<pre>    Default state:      Color is off
    Default action:     Solid fill.
    Valid args:         See set_color()
</pre>
<p>The set_fg_color() method can be used to set the foreground colour of a pattern.</p>
<p>For further examples see the 'Patterns' worksheet created by formats.pl.</p> <h3><b>set_border()</b></h3>
<pre>    Also applies to:    set_bottom()
                        set_top()
                        set_left()
                        set_right()
    Default state:      Border is off
    Default action:     Set border type 1
    Valid args:         0-13, See below.
</pre>
<p>A cell border is comprised of a border on the bottom, top, left and right. These can be set to the same value using set_border() or individually using the relevant method calls shown above.</p>
<p>The following shows the border styles sorted by Excel::Writer::XLSX index number:</p>

<pre>    Index   Name            Weight   Style
    =====   =============   ======   ===========
    0       None            0
    1       Continuous      1        -----------
    2       Continuous      2        -----------
    3       Dash            1        - - - - - -
    4       Dot             1        . . . . . .
    5       Continuous      3        -----------
    6       Double          3        ===========
    7       Continuous      0        -----------
    8       Dash            2        - - - - - -
    9       Dash Dot        1        - . - . - .
    10      Dash Dot        2        - . - . - .
    11      Dash Dot Dot    1        - . . - . .
    12      Dash Dot Dot    2        - . . - . .
    13      SlantDash Dot   2        / - . / - .
</pre>
<p>The following shows the borders sorted by style:</p>

<pre>    Name            Weight   Style         Index
    =============   ======   ===========   =====
    Continuous      0        -----------   7
    Continuous      1        -----------   1
    Continuous      2        -----------   2
    Continuous      3        -----------   5
    Dash            1        - - - - - -   3
    Dash            2        - - - - - -   8
    Dash Dot        1        - . - . - .   9
    Dash Dot        2        - . - . - .   10
    Dash Dot Dot    1        - . . - . .   11
    Dash Dot Dot    2        - . . - . .   12
    Dot             1        . . . . . .   4
    Double          3        ===========   6
    None            0                      0
    SlantDash Dot   2        / - . / - .   13
</pre>
<p>The following shows the borders in the order shown in the Excel Dialog.</p>

<pre>    Index   Style             Index   Style
    =====   =====             =====   =====
    0       None              12      - . . - . .
    7       -----------       13      / - . / - .
    4       . . . . . .       10      - . - . - .
    11      - . . - . .       8       - - - - - -
    9       - . - . - .       2       -----------
    3       - - - - - -       5       -----------
    1       -----------       6       ===========
</pre>
<p>Examples of the available border styles are shown in the 'Borders' worksheet created by formats.pl.</p> <h3><b>set_border_color()</b></h3>
<pre>    Also applies to:    set_bottom_color()
                        set_top_color()
                        set_left_color()
                        set_right_color()
    Default state:      Color is off
    Default action:     Undefined
    Valid args:         See set_color()
</pre>
<p>Set the colour of the cell borders. A cell border is comprised of a border on the bottom, top, left and right. These can be set to the same colour using set_border_color() or individually using the relevant method calls shown above. Examples of the border styles and colours are shown in the 'Borders' worksheet created by formats.pl.</p> <h3><b>set_diag_type()</b></h3>
<pre>    Default state:      Diagonal border is off.
    Default action:     None.
    Valid args:         1-3, See below.
</pre>
<p>Set the diagonal border type for the cell. Three types of diagonal borders are available in Excel:</p>

<pre>   1: From bottom left to top right.
   2: From top left to bottom right.
   3: Same as 1 and 2 combined.
</pre>
<p>For example:</p>

<pre>    $format-&gt;set_diag_type( 3 );
</pre> <h3><b>set_diag_border()</b></h3>
<pre>    Default state:      Border is off
    Default action:     Set border type 1
    Valid args:         0-13, See below.
</pre>
<p>Set the diagonal border style. Same as the parameter to set_border() above.</p> <h3><b>set_diag_color()</b></h3>
<pre>    Default state:      Color is off
    Default action:     Undefined
    Valid args:         See set_color()
</pre>
<p>Set the colour of the diagonal cell border:</p>

<pre>    $format-&gt;set_diag_type( 3 );
    $format-&gt;set_diag_border( 7 );
    $format-&gt;set_diag_color( 'red' );
</pre> <h3><b>set_quote_prefix()</b></h3>
<pre>    Default state:      quote prefix is off
    Default action:     Turn quote prefix on
    Valid args:         0, 1
</pre>
<p>Set the quote prefix property of a format to ensure a string is treated as a string after editing. This is the same as prefixing the string with a single quote in Excel. You don't need to add the quote to the string but you do need to add the format.</p>
<p>Set the quote prefix property of the format:</p>

<pre>    $format-&gt;set_quote_prefix();  # Turn quote prefix on
</pre> <h3>copy( $format )</h3>
<p>This method is used to copy all of the properties from one Format object to another:</p>

<pre>    my $lorry1 = $workbook-&gt;add_format();
    $lorry1-&gt;set_bold();
    $lorry1-&gt;set_italic();
    $lorry1-&gt;set_color( 'red' );    # lorry1 is bold, italic and red
    my $lorry2 = $workbook-&gt;add_format();
    $lorry2-&gt;copy( $lorry1 );
    $lorry2-&gt;set_color( 'yellow' );    # lorry2 is bold, italic and yellow
</pre>
<p>The copy() method is only useful if you are using the method interface to Format properties. It generally isn't required if you are setting Format properties directly using hashes.</p>
<p>Note: this is not a copy constructor, both objects must exist prior to copying.</p> <h2>UNICODE IN EXCEL</h2>
<p>The following is a brief introduction to handling Unicode in &quot;Excel::Writer::XLSX&quot;.</p>
<p><i>For a more general introduction to Unicode handling in Perl see</i> perlunitut and perluniintro.</p>
<p>Excel::Writer::XLSX writer differs from Spreadsheet::WriteExcel in that it only handles Unicode data in &quot;UTF-8&quot; format and doesn't try to handle legacy UTF-16 Excel formats.</p>
<p>If the data is in &quot;UTF-8&quot; format then Excel::Writer::XLSX will handle it automatically.</p>
<p>If you are dealing with non-ASCII characters that aren't in &quot;UTF-8&quot; then perl provides useful tools in the guise of the &quot;Encode&quot; module to help you to convert to the required format. For example:</p>

<pre>    use Encode 'decode';
    my $string = 'some string with koi8-r characters';
       $string = decode('koi8-r', $string); # koi8-r to utf8
</pre>
<p>Alternatively you can read data from an encoded file and convert it to &quot;UTF-8&quot; as you read it in:</p>

<pre>    my $file = 'unicode_koi8r.txt';
    open FH, '&lt;:encoding(koi8-r)', $file or die &quot;Couldn't open $file: $!\n&quot;;
    my $row = 0;
    while ( &lt;FH&gt; ) {
        # Data read in is now in utf8 format.
        chomp;
        $worksheet-&gt;write( $row++, 0, $_ );
    }
</pre>
<p>These methodologies are explained in more detail in perlunitut, perluniintro and perlunicode.</p>
<p>If the program contains UTF-8 text then you will also need to add &quot;use utf8&quot; to the includes:</p>

<pre>    use utf8;
    ...
    $worksheet-&gt;write( 'A1', 'Some UTF-8 string' );
</pre>
<p>See also the &quot;unicode_*.pl&quot; programs in the examples directory of the distro.</p> <h2>WORKING WITH COLOURS</h2>
<p>Throughout Excel::Writer::XLSX colours can be specified using a Html style &quot;#RRGGBB&quot; value. For example with a Format object:</p>

<pre>    $format-&gt;set_color( '#FF0000' );
</pre>
<p>For backward compatibility a limited number of color names are supported:</p>

<pre>    $format-&gt;set_color( 'red' );
</pre>
<p>The color names supported are:</p>

<pre>    black
    blue
    brown
    cyan
    gray
    green
    lime
    magenta
    navy
    orange
    pink
    purple
    red
    silver
    white
    yellow
</pre>
<p>See also &quot;colors.pl&quot; in the &quot;examples&quot; directory.</p> <h2>DATES AND TIME IN EXCEL</h2>
<p>There are two important things to understand about dates and times in Excel:</p>
<dl> 
<dt>1 A date/time in Excel is a real number plus an Excel number format.</dt> 
 
<dt>2 Excel::Writer::XLSX doesn't automatically convert date/time strings in write() to an Excel date/time.</dt> 

</dl>
<p>These two points are explained in more detail below along with some suggestions on how to convert times and dates to the required format.</p> <h3>An Excel date/time is a number plus a format</h3>
<p>If you write a date string with write() then all you will get is a string:</p>

<pre>    $worksheet-&gt;write( 'A1', '02/03/04' );   # !! Writes a string not a date. !!
</pre>
<p>Dates and times in Excel are represented by real numbers, for example &quot;Jan 1 2001 12:30 PM&quot; is represented by the number 36892.521.</p>
<p>The integer part of the number stores the number of days since the epoch and the fractional part stores the percentage of the day.</p>
<p>A date or time in Excel is just like any other number. To have the number display as a date you must apply an Excel number format to it. Here are some examples.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'date_examples.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    $worksheet-&gt;set_column( 'A:A', 30 );    # For extra visibility.
    my $number = 39506.5;
    $worksheet-&gt;write( 'A1', $number );             #   39506.5
    my $format2 = $workbook-&gt;add_format( num_format =&gt; 'dd/mm/yy' );
    $worksheet-&gt;write( 'A2', $number, $format2 );    #  28/02/08
    my $format3 = $workbook-&gt;add_format( num_format =&gt; 'mm/dd/yy' );
    $worksheet-&gt;write( 'A3', $number, $format3 );    #  02/28/08
    my $format4 = $workbook-&gt;add_format( num_format =&gt; 'd-m-yyyy' );
    $worksheet-&gt;write( 'A4', $number, $format4 );    #  28-2-2008
    my $format5 = $workbook-&gt;add_format( num_format =&gt; 'dd/mm/yy hh:mm' );
    $worksheet-&gt;write( 'A5', $number, $format5 );    #  28/02/08 12:00
    my $format6 = $workbook-&gt;add_format( num_format =&gt; 'd mmm yyyy' );
    $worksheet-&gt;write( 'A6', $number, $format6 );    # 28 Feb 2008
    my $format7 = $workbook-&gt;add_format( num_format =&gt; 'mmm d yyyy hh:mm AM/PM' );
    $worksheet-&gt;write('A7', $number , $format7);     #  Feb 28 2008 12:00 PM
    $workbook-&gt;close();
</pre> <h3>Excel::Writer::XLSX doesn't automatically convert date/time strings</h3>
<p>Excel::Writer::XLSX doesn't automatically convert input date strings into Excel's formatted date numbers due to the large number of possible date formats and also due to the possibility of misinterpretation.</p>
<p>For example, does &quot;02/03/04&quot; mean March 2 2004, February 3 2004 or even March 4 2002.</p>
<p>Therefore, in order to handle dates you will have to convert them to numbers and apply an Excel format. Some methods for converting dates are listed in the next section.</p>
<p>The most direct way is to convert your dates to the ISO8601 &quot;yyyy-mm-ddThh:mm:ss.sss&quot; date format and use the write_date_time() worksheet method:</p>

<pre>    $worksheet-&gt;write_date_time( 'A2', '2001-01-01T12:20', $format );
</pre>
<p>See the write_date_time() section of the documentation for more details.</p>
<p>A general methodology for handling date strings with write_date_time() is:</p>

<pre>    1. Identify incoming date/time strings with a regex.
    2. Extract the component parts of the date/time using the same regex.
    3. Convert the date/time to the ISO8601 format.
    4. Write the date/time using write_date_time() and a number format.
</pre>
<p>Here is an example:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'example.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # Set the default format for dates.
    my $date_format = $workbook-&gt;add_format( num_format =&gt; 'mmm d yyyy' );
    # Increase column width to improve visibility of data.
    $worksheet-&gt;set_column( 'A:C', 20 );
    # Simulate reading from a data source.
    my $row = 0;
    while ( &lt;DATA&gt; ) {
        chomp;
        my $col  = 0;
        my @data = split ' ';
        for my $item ( @data ) {
            # Match dates in the following formats: d/m/yy, d/m/yyyy
            if ( $item =~ qr[^(\d{1,2})/(\d{1,2})/(\d{4})$] ) {
                # Change to the date format required by write_date_time().
                my $date = sprintf &quot;%4d-%02d-%02dT&quot;, $3, $2, $1;
                $worksheet-&gt;write_date_time( $row, $col++, $date,
                    $date_format );
            }
            else {
                # Just plain data
                $worksheet-&gt;write( $row, $col++, $item );
            }
        }
        $row++;
    }
    $workbook-&gt;close();
    __DATA__
    Item    Cost    Date
    Book    10      1/9/2007
    Beer    4       12/9/2007
    Bed     500     5/10/2007
</pre>
<p>For a slightly more advanced solution you can modify the write() method to handle date formats of your choice via the add_write_handler() method. See the add_write_handler() section of the docs and the write_handler3.pl and write_handler4.pl programs in the examples directory of the distro.</p> <h3>Converting dates and times to an Excel date or time</h3>
<p>The write_date_time() method above is just one way of handling dates and times.</p>
<p>You can also use the convert_date_time() worksheet method to convert from an ISO8601 style date string to an Excel date and time number.</p>
<p>The Excel::Writer::XLSX::Utility module which is included in the distro has date/time handling functions:</p>

<pre>    use Excel::Writer::XLSX::Utility;
    $date           = xl_date_list(2002, 1, 1);         # 37257
    $date           = xl_parse_date(&quot;11 July 1997&quot;);    # 35622
    $time           = xl_parse_time('3:21:36 PM');      # 0.64
    $date           = xl_decode_date_EU(&quot;13 May 2002&quot;); # 37389
</pre>
<p>Note: some of these functions require additional CPAN modules.</p>
<p>For date conversions using the CPAN &quot;DateTime&quot; framework see DateTime::Format::Excel &lt;http://search.cpan.org/search?dist=DateTime-Format-Excel&gt;.</p> <h2>OUTLINES AND GROUPING IN EXCEL</h2>
<p>Excel allows you to group rows or columns so that they can be hidden or displayed with a single mouse click. This feature is referred to as outlines.</p>
<p>Outlines can reduce complex data down to a few salient sub-totals or summaries.</p>
<p>This feature is best viewed in Excel but the following is an ASCII representation of what a worksheet with three outlines might look like. Rows 3-4 and rows 7-8 are grouped at level 2. Rows 2-9 are grouped at level 1. The lines at the left hand side are called outline level bars.</p>

<pre>            ------------------------------------------
     1 2 3 |   |   A   |   B   |   C   |   D   |  ...
            ------------------------------------------
      _    | 1 |   A   |       |       |       |  ...
     |  _  | 2 |   B   |       |       |       |  ...
     | |   | 3 |  (C)  |       |       |       |  ...
     | |   | 4 |  (D)  |       |       |       |  ...
     | -   | 5 |   E   |       |       |       |  ...
     |  _  | 6 |   F   |       |       |       |  ...
     | |   | 7 |  (G)  |       |       |       |  ...
     | |   | 8 |  (H)  |       |       |       |  ...
     | -   | 9 |   I   |       |       |       |  ...
     -     | . |  ...  |  ...  |  ...  |  ...  |  ...
</pre>
<p>Clicking the minus sign on each of the level 2 outlines will collapse and hide the data as shown in the next figure. The minus sign changes to a plus sign to indicate that the data in the outline is hidden.</p>

<pre>            ------------------------------------------
     1 2 3 |   |   A   |   B   |   C   |   D   |  ...
            ------------------------------------------
      _    | 1 |   A   |       |       |       |  ...
     |     | 2 |   B   |       |       |       |  ...
     | +   | 5 |   E   |       |       |       |  ...
     |     | 6 |   F   |       |       |       |  ...
     | +   | 9 |   I   |       |       |       |  ...
     -     | . |  ...  |  ...  |  ...  |  ...  |  ...
</pre>
<p>Clicking on the minus sign on the level 1 outline will collapse the remaining rows as follows:</p>

<pre>            ------------------------------------------
     1 2 3 |   |   A   |   B   |   C   |   D   |  ...
            ------------------------------------------
           | 1 |   A   |       |       |       |  ...
     +     | . |  ...  |  ...  |  ...  |  ...  |  ...
</pre>
<p>Grouping in &quot;Excel::Writer::XLSX&quot; is achieved by setting the outline level via the set_row() and set_column() worksheet methods:</p>

<pre>    set_row( $row, $height, $format, $hidden, $level, $collapsed )
    set_column( $first_col, $last_col, $width, $format, $hidden, $level, $collapsed )
</pre>
<p>The following example sets an outline level of 1 for rows 2 and 3 (zero-indexed) and columns B to G. The parameters $height and $XF are assigned default values since they are undefined:</p>

<pre>    $worksheet-&gt;set_row( 1, undef, undef, 0, 1 );
    $worksheet-&gt;set_row( 2, undef, undef, 0, 1 );
    $worksheet-&gt;set_column( 'B:G', undef, undef, 0, 1 );
</pre>
<p>Excel allows up to 7 outline levels. Therefore the $level parameter should be in the range &quot;0 &lt;= $level &lt;= 7&quot;.</p>
<p>Rows and columns can be collapsed by setting the $hidden flag for the hidden rows/columns and setting the $collapsed flag for the row/column that has the collapsed &quot;+&quot; symbol:</p>

<pre>    $worksheet-&gt;set_row( 1, undef, undef, 1, 1 );
    $worksheet-&gt;set_row( 2, undef, undef, 1, 1 );
    $worksheet-&gt;set_row( 3, undef, undef, 0, 0, 1 );          # Collapsed flag.
    $worksheet-&gt;set_column( 'B:G', undef, undef, 1, 1 );
    $worksheet-&gt;set_column( 'H:H', undef, undef, 0, 0, 1 );   # Collapsed flag.
</pre>
<p>Note: Setting the $collapsed flag is particularly important for compatibility with OpenOffice.org and Gnumeric.</p>
<p>For a more complete example see the &quot;outline.pl&quot; and &quot;outline_collapsed.pl&quot; programs in the examples directory of the distro.</p>
<p>Some additional outline properties can be set via the outline_settings() worksheet method, see above.</p> <h2>DATA VALIDATION IN EXCEL</h2>
<p>Data validation is a feature of Excel which allows you to restrict the data that a users enters in a cell and to display help and warning messages. It also allows you to restrict input to values in a drop down list.</p>
<p>A typical use case might be to restrict data in a cell to integer values in a certain range, to provide a help message to indicate the required value and to issue a warning if the input data doesn't meet the stated criteria. In Excel::Writer::XLSX we could do that as follows:</p>

<pre>    $worksheet-&gt;data_validation('B3',
        {
            validate        =&gt; 'integer',
            criteria        =&gt; 'between',
            minimum         =&gt; 1,
            maximum         =&gt; 100,
            input_title     =&gt; 'Input an integer:',
            input_message   =&gt; 'Between 1 and 100',
            error_message   =&gt; 'Sorry, try again.',
        });
</pre>
<p>For more information on data validation see the following Microsoft support article &quot;Description and examples of data validation in Excel&quot;: &lt;http://support.microsoft.com/kb/211485&gt;.</p>
<p>The following sections describe how to use the data_validation() method and its various options.</p> <h3>data_validation( $row, $col, { parameter =&gt; 'value', ... } )</h3>
<p>The data_validation() method is used to construct an Excel data validation.</p>
<p>It can be applied to a single cell or a range of cells. You can pass 3 parameters such as &quot;($row, $col, {...})&quot; or 5 parameters such as &quot;($first_row, $first_col, $last_row, $last_col, {...})&quot;. You can also use &quot;A1&quot; style notation. For example:</p>

<pre>    $worksheet-&gt;data_validation( 0, 0,       {...} );
    $worksheet-&gt;data_validation( 0, 0, 4, 1, {...} );
    # Which are the same as:
    $worksheet-&gt;data_validation( 'A1',       {...} );
    $worksheet-&gt;data_validation( 'A1:B5',    {...} );
</pre>
<p>See also the note about &quot;Cell notation&quot; for more information.</p>
<p>The last parameter in data_validation() must be a hash ref containing the parameters that describe the type and style of the data validation. The allowable parameters are:</p>

<pre>    validate
    criteria
    value | minimum | source
    maximum
    ignore_blank
    dropdown
    input_title
    input_message
    show_input
    error_title
    error_message
    error_type
    show_error
</pre>
<p>These parameters are explained in the following sections. Most of the parameters are optional, however, you will generally require the three main options &quot;validate&quot;, &quot;criteria&quot; and &quot;value&quot;.</p>

<pre>    $worksheet-&gt;data_validation('B3',
        {
            validate =&gt; 'integer',
            criteria =&gt; '&gt;',
            value    =&gt; 100,
        });
</pre>
<p>The &quot;data_validation&quot; method returns:</p>

<pre>     0 for success.
    -1 for insufficient number of arguments.
    -2 for row or column out of bounds.
    -3 for incorrect parameter or value.
</pre> <h3>validate</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;validate&quot; parameter is used to set the type of data that you wish to validate. It is always required and it has no default value. Allowable values are:</p>

<pre>    any
    integer
    decimal
    list
    date
    time
    length
    custom
</pre>
<ul> <li><b>any</b> is used to specify that the type of data is unrestricted. This is useful to display an input message without restricting the data that can be entered.</li> <li><b>integer</b> restricts the cell to integer values. Excel refers to this as 'whole number'.  <pre>    validate =&gt; 'integer',
    criteria =&gt; '&gt;',
    value    =&gt; 100,
    </pre> </li> <li><b>decimal</b> restricts the cell to decimal values.  <pre>    validate =&gt; 'decimal',
    criteria =&gt; '&gt;',
    value    =&gt; 38.6,
    </pre> </li> <li><b>list</b> restricts the cell to a set of user specified values. These can be passed in an array ref or as a cell range (named ranges aren't currently supported):  <pre>    validate =&gt; 'list',
    value    =&gt; ['open', 'high', 'close'],
    # Or like this:
    value    =&gt; 'B1:B3',
    </pre> <p>Excel requires that range references are only to cells on the same worksheet.</p> </li> <li><b>date</b> restricts the cell to date values. Dates in Excel are expressed as integer values but you can also pass an ISO8601 style string as used in write_date_time(). See also &quot;DATES AND TIME IN EXCEL&quot; for more information about working with Excel's dates.  <pre>    validate =&gt; 'date',
    criteria =&gt; '&gt;',
    value    =&gt; 39653, # 24 July 2008
    # Or like this:
    value    =&gt; '2008-07-24T',
    </pre> </li> <li><b>time</b> restricts the cell to time values. Times in Excel are expressed as decimal values but you can also pass an ISO8601 style string as used in write_date_time(). See also &quot;DATES AND TIME IN EXCEL&quot; for more information about working with Excel's times.  <pre>    validate =&gt; 'time',
    criteria =&gt; '&gt;',
    value    =&gt; 0.5, # Noon
    # Or like this:
    value    =&gt; 'T12:00:00',
    </pre> </li> <li><b>length</b> restricts the cell data based on an integer string length. Excel refers to this as 'Text length'.  <pre>    validate =&gt; 'length',
    criteria =&gt; '&gt;',
    value    =&gt; 10,
    </pre> </li> <li><b>custom</b> restricts the cell based on an external Excel formula that returns a &quot;TRUE/FALSE&quot; value.  <pre>    validate =&gt; 'custom',
    value    =&gt; '=IF(A10&gt;B10,TRUE,FALSE)',
    </pre> </li>
</ul> <h3>criteria</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;criteria&quot; parameter is used to set the criteria by which the data in the cell is validated. It is almost always required except for the &quot;list&quot; and &quot;custom&quot; validate options. It has no default value. Allowable values are:</p>

<pre>    'between'
    'not between'
    'equal to'                  |  '=='  |  '='
    'not equal to'              |  '!='  |  '&lt;&gt;'
    'greater than'              |  '&gt;'
    'less than'                 |  '&lt;'
    'greater than or equal to'  |  '&gt;='
    'less than or equal to'     |  '&lt;='
</pre>
<p>You can either use Excel's textual description strings, in the first column above, or the more common symbolic alternatives. The following are equivalent:</p>

<pre>    validate =&gt; 'integer',
    criteria =&gt; 'greater than',
    value    =&gt; 100,
    validate =&gt; 'integer',
    criteria =&gt; '&gt;',
    value    =&gt; 100,
</pre>
<p>The &quot;list&quot; and &quot;custom&quot; validate options don't require a &quot;criteria&quot;. If you specify one it will be ignored.</p>

<pre>    validate =&gt; 'list',
    value    =&gt; ['open', 'high', 'close'],
    validate =&gt; 'custom',
    value    =&gt; '=IF(A10&gt;B10,TRUE,FALSE)',
</pre> <h3>value | minimum | source</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;value&quot; parameter is used to set the limiting value to which the &quot;criteria&quot; is applied. It is always required and it has no default value. You can also use the synonyms &quot;minimum&quot; or &quot;source&quot; to make the validation a little clearer and closer to Excel's description of the parameter:</p>

<pre>    # Use 'value'
    validate =&gt; 'integer',
    criteria =&gt; '&gt;',
    value    =&gt; 100,
    # Use 'minimum'
    validate =&gt; 'integer',
    criteria =&gt; 'between',
    minimum  =&gt; 1,
    maximum  =&gt; 100,
    # Use 'source'
    validate =&gt; 'list',
    source   =&gt; '$B$1:$B$3',
</pre> <h3>maximum</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;maximum&quot; parameter is used to set the upper limiting value when the &quot;criteria&quot; is either 'between' or 'not between':</p>

<pre>    validate =&gt; 'integer',
    criteria =&gt; 'between',
    minimum  =&gt; 1,
    maximum  =&gt; 100,
</pre> <h3>ignore_blank</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;ignore_blank&quot; parameter is used to toggle on and off the 'Ignore blank' option in the Excel data validation dialog. When the option is on the data validation is not applied to blank data in the cell. It is on by default.</p>

<pre>    ignore_blank =&gt; 0,  # Turn the option off
</pre> <h3>dropdown</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;dropdown&quot; parameter is used to toggle on and off the 'In-cell dropdown' option in the Excel data validation dialog. When the option is on a dropdown list will be shown for &quot;list&quot; validations. It is on by default.</p>

<pre>    dropdown =&gt; 0,      # Turn the option off
</pre> <h3>input_title</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;input_title&quot; parameter is used to set the title of the input message that is displayed when a cell is entered. It has no default value and is only displayed if the input message is displayed. See the &quot;input_message&quot; parameter below.</p>

<pre>    input_title   =&gt; 'This is the input title',
</pre>
<p>The maximum title length is 32 characters.</p> <h3>input_message</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;input_message&quot; parameter is used to set the input message that is displayed when a cell is entered. It has no default value.</p>

<pre>    validate      =&gt; 'integer',
    criteria      =&gt; 'between',
    minimum       =&gt; 1,
    maximum       =&gt; 100,
    input_title   =&gt; 'Enter the applied discount:',
    input_message =&gt; 'between 1 and 100',
</pre>
<p>The message can be split over several lines using newlines, &quot;\n&quot; in double quoted strings.</p>

<pre>    input_message =&gt; &quot;This is\na test.&quot;,
</pre>
<p>The maximum message length is 255 characters.</p> <h3>show_input</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;show_input&quot; parameter is used to toggle on and off the 'Show input message when cell is selected' option in the Excel data validation dialog. When the option is off an input message is not displayed even if it has been set using &quot;input_message&quot;. It is on by default.</p>

<pre>    show_input =&gt; 0,      # Turn the option off
</pre> <h3>error_title</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;error_title&quot; parameter is used to set the title of the error message that is displayed when the data validation criteria is not met. The default error title is 'Microsoft Excel'.</p>

<pre>    error_title   =&gt; 'Input value is not valid',
</pre>
<p>The maximum title length is 32 characters.</p> <h3>error_message</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;error_message&quot; parameter is used to set the error message that is displayed when a cell is entered. The default error message is &quot;The value you entered is not valid.\nA user has restricted values that can be entered into the cell.&quot;.</p>

<pre>    validate      =&gt; 'integer',
    criteria      =&gt; 'between',
    minimum       =&gt; 1,
    maximum       =&gt; 100,
    error_title   =&gt; 'Input value is not valid',
    error_message =&gt; 'It should be an integer between 1 and 100',
</pre>
<p>The message can be split over several lines using newlines, &quot;\n&quot; in double quoted strings.</p>

<pre>    input_message =&gt; &quot;This is\na test.&quot;,
</pre>
<p>The maximum message length is 255 characters.</p> <h3>error_type</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;error_type&quot; parameter is used to specify the type of error dialog that is displayed. There are 3 options:</p>

<pre>    'stop'
    'warning'
    'information'
</pre>
<p>The default is 'stop'.</p> <h3>show_error</h3>
<p>This parameter is passed in a hash ref to data_validation().</p>
<p>The &quot;show_error&quot; parameter is used to toggle on and off the 'Show error alert after invalid data is entered' option in the Excel data validation dialog. When the option is off an error message is not displayed even if it has been set using &quot;error_message&quot;. It is on by default.</p>

<pre>    show_error =&gt; 0,      # Turn the option off
</pre> <h3>Data Validation Examples</h3>
<p>Example 1. Limiting input to an integer greater than a fixed value.</p>

<pre>    $worksheet-&gt;data_validation('A1',
        {
            validate        =&gt; 'integer',
            criteria        =&gt; '&gt;',
            value           =&gt; 0,
        });
</pre>
<p>Example 2. Limiting input to an integer greater than a fixed value where the value is referenced from a cell.</p>

<pre>    $worksheet-&gt;data_validation('A2',
        {
            validate        =&gt; 'integer',
            criteria        =&gt; '&gt;',
            value           =&gt; '=E3',
        });
</pre>
<p>Example 3. Limiting input to a decimal in a fixed range.</p>

<pre>    $worksheet-&gt;data_validation('A3',
        {
            validate        =&gt; 'decimal',
            criteria        =&gt; 'between',
            minimum         =&gt; 0.1,
            maximum         =&gt; 0.5,
        });
</pre>
<p>Example 4. Limiting input to a value in a dropdown list.</p>

<pre>    $worksheet-&gt;data_validation('A4',
        {
            validate        =&gt; 'list',
            source          =&gt; ['open', 'high', 'close'],
        });
</pre>
<p>Example 5. Limiting input to a value in a dropdown list where the list is specified as a cell range.</p>

<pre>    $worksheet-&gt;data_validation('A5',
        {
            validate        =&gt; 'list',
            source          =&gt; '=$E$4:$G$4',
        });
</pre>
<p>Example 6. Limiting input to a date in a fixed range.</p>

<pre>    $worksheet-&gt;data_validation('A6',
        {
            validate        =&gt; 'date',
            criteria        =&gt; 'between',
            minimum         =&gt; '2008-01-01T',
            maximum         =&gt; '2008-12-12T',
        });
</pre>
<p>Example 7. Displaying a message when the cell is selected.</p>

<pre>    $worksheet-&gt;data_validation('A7',
        {
            validate      =&gt; 'integer',
            criteria      =&gt; 'between',
            minimum       =&gt; 1,
            maximum       =&gt; 100,
            input_title   =&gt; 'Enter an integer:',
            input_message =&gt; 'between 1 and 100',
        });
</pre>
<p>See also the &quot;data_validate.pl&quot; program in the examples directory of the distro.</p> <h2>CONDITIONAL FORMATTING IN EXCEL</h2>
<p>Conditional formatting is a feature of Excel which allows you to apply a format to a cell or a range of cells based on a certain criteria.</p>
<p>For example the following criteria is used to highlight cells &gt;= 50 in red in the &quot;conditional_format.pl&quot; example from the distro:</p>

<pre>    # Write a conditional format over a range.
    $worksheet-&gt;conditional_formatting( 'B3:K12',
        {
            type     =&gt; 'cell',
            criteria =&gt; '&gt;=',
            value    =&gt; 50,
            format   =&gt; $format1,
        }
    );
</pre> <h3>conditional_formatting( $row, $col, { parameter =&gt; 'value', ... } )</h3>
<p>The conditional_formatting() method is used to apply formatting based on user defined criteria to an Excel::Writer::XLSX file.</p>
<p>It can be applied to a single cell or a range of cells. You can pass 3 parameters such as &quot;($row, $col, {...})&quot; or 5 parameters such as &quot;($first_row, $first_col, $last_row, $last_col, {...})&quot;. You can also use &quot;A1&quot; style notation. For example:</p>

<pre>    $worksheet-&gt;conditional_formatting( 0, 0,       {...} );
    $worksheet-&gt;conditional_formatting( 0, 0, 4, 1, {...} );
    # Which are the same as:
    $worksheet-&gt;conditional_formatting( 'A1',       {...} );
    $worksheet-&gt;conditional_formatting( 'A1:B5',    {...} );
</pre>
<p>See also the note about &quot;Cell notation&quot; for more information.</p>
<p>Using &quot;A1&quot; style notation is also possible to specify non-contiguous ranges, separated by a comma. For example:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:D5,A8:D12', {...} );
</pre>
<p>The last parameter in conditional_formatting() must be a hash ref containing the parameters that describe the type and style of the data validation. The main parameters are:</p>

<pre>    type
    format
    criteria
    value
    minimum
    maximum
</pre>
<p>Other, less commonly used parameters are:</p>

<pre>    min_type
    mid_type
    max_type
    min_value
    mid_value
    max_value
    min_color
    mid_color
    max_color
    bar_color
    bar_only
    bar_solid
    bar_negative_color
    bar_border_color
    bar_negative_border_color
    bar_negative_color_same
    bar_negative_border_color_same
    bar_no_border
    bar_direction
    bar_axis_position
    bar_axis_color
    data_bar_2010
    icon_style
    icons
    reverse_icons
    icons_only
    stop_if_true
    multi_range
</pre>
<p>Additional parameters which are used for specific conditional format types are shown in the relevant sections below.</p> <h3>type</h3>
<p>This parameter is passed in a hash ref to conditional_formatting().</p>
<p>The &quot;type&quot; parameter is used to set the type of conditional formatting that you wish to apply. It is always required and it has no default value. Allowable &quot;type&quot; values and their associated parameters are:</p>

<pre>    Type            Parameters
    ====            ==========
    cell            criteria
                    value
                    minimum
                    maximum
                    format
    date            criteria
                    value
                    minimum
                    maximum
                    format
    time_period     criteria
                    format
    text            criteria
                    value
                    format
    average         criteria
                    format
    duplicate       format
    unique          format
    top             criteria
                    value
                    format
    bottom          criteria
                    value
                    format
    blanks          format
    no_blanks       format
    errors          format
    no_errors       format
    formula         criteria
                    format
    2_color_scale   min_type
                    max_type
                    min_value
                    max_value
                    min_color
                    max_color
    3_color_scale   min_type
                    mid_type
                    max_type
                    min_value
                    mid_value
                    max_value
                    min_color
                    mid_color
                    max_color
    data_bar        min_type
                    max_type
                    min_value
                    max_value
                    bar_only
                    bar_color
                    bar_solid*
                    bar_negative_color*
                    bar_border_color*
                    bar_negative_border_color*
                    bar_negative_color_same*
                    bar_negative_border_color_same*
                    bar_no_border*
                    bar_direction*
                    bar_axis_position*
                    bar_axis_color*
                    data_bar_2010*
    icon_set        icon_style
                    reverse_icons
                    icons
                    icons_only
</pre>
<p>Data bar parameters marked with (*) are only available in Excel 2010 and later. Files that use these properties can still be opened in Excel 2007 but the data bars will be displayed without them.</p> <h3>type =&gt; 'cell'</h3>
<p>This is the most common conditional formatting type. It is used when a format is applied to a cell based on a simple criterion. For example:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1',
        {
            type     =&gt; 'cell',
            criteria =&gt; 'greater than',
            value    =&gt; 5,
            format   =&gt; $red_format,
        }
    );
</pre>
<p>Or, using the &quot;between&quot; criteria:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'C1:C4',
        {
            type     =&gt; 'cell',
            criteria =&gt; 'between',
            minimum  =&gt; 20,
            maximum  =&gt; 30,
            format   =&gt; $green_format,
        }
    );
</pre> <h3>criteria</h3>
<p>The &quot;criteria&quot; parameter is used to set the criteria by which the cell data will be evaluated. It has no default value. The most common criteria as applied to &quot;{ type =&gt; 'cell' }&quot; are:</p>

<pre>    'between'
    'not between'
    'equal to'                  |  '=='  |  '='
    'not equal to'              |  '!='  |  '&lt;&gt;'
    'greater than'              |  '&gt;'
    'less than'                 |  '&lt;'
    'greater than or equal to'  |  '&gt;='
    'less than or equal to'     |  '&lt;='
</pre>
<p>You can either use Excel's textual description strings, in the first column above, or the more common symbolic alternatives.</p>
<p>Additional criteria which are specific to other conditional format types are shown in the relevant sections below.</p> <h3>value</h3>
<p>The &quot;value&quot; is generally used along with the &quot;criteria&quot; parameter to set the rule by which the cell data will be evaluated.</p>

<pre>    type     =&gt; 'cell',
    criteria =&gt; '&gt;',
    value    =&gt; 5
    format   =&gt; $format,
</pre>
<p>The &quot;value&quot; property can also be an cell reference.</p>

<pre>    type     =&gt; 'cell',
    criteria =&gt; '&gt;',
    value    =&gt; '$C$1',
    format   =&gt; $format,
</pre> <h3>format</h3>
<p>The &quot;format&quot; parameter is used to specify the format that will be applied to the cell when the conditional formatting criterion is met. The format is created using the add_format() method in the same way as cell formats:</p>

<pre>    $format = $workbook-&gt;add_format( bold =&gt; 1, italic =&gt; 1 );
    $worksheet-&gt;conditional_formatting( 'A1',
        {
            type     =&gt; 'cell',
            criteria =&gt; '&gt;',
            value    =&gt; 5
            format   =&gt; $format,
        }
    );
</pre>
<p>The conditional format follows the same rules as in Excel: it is superimposed over the existing cell format and not all font and border properties can be modified. Font properties that can't be modified are font name, font size, superscript and subscript. The border property that cannot be modified is diagonal borders.</p>
<p>Excel specifies some default formats to be used with conditional formatting. You can replicate them using the following Excel::Writer::XLSX formats:</p>

<pre>    # Light red fill with dark red text.
    my $format1 = $workbook-&gt;add_format(
        bg_color =&gt; '#FFC7CE',
        color    =&gt; '#9C0006',
    );
    # Light yellow fill with dark yellow text.
    my $format2 = $workbook-&gt;add_format(
        bg_color =&gt; '#FFEB9C',
        color    =&gt; '#9C6500',
    );
    # Green fill with dark green text.
    my $format3 = $workbook-&gt;add_format(
        bg_color =&gt; '#C6EFCE',
        color    =&gt; '#006100',
    );
</pre> <h3>minimum</h3>
<p>The &quot;minimum&quot; parameter is used to set the lower limiting value when the &quot;criteria&quot; is either 'between' or 'not between':</p>

<pre>    validate =&gt; 'integer',
    criteria =&gt; 'between',
    minimum  =&gt; 1,
    maximum  =&gt; 100,
</pre> <h3>maximum</h3>
<p>The &quot;maximum&quot; parameter is used to set the upper limiting value when the &quot;criteria&quot; is either 'between' or 'not between'. See the previous example.</p> <h3>type =&gt; 'date'</h3>
<p>The &quot;date&quot; type is the same as the &quot;cell&quot; type and uses the same criteria and values. However it allows the &quot;value&quot;, &quot;minimum&quot; and &quot;maximum&quot; properties to be specified in the ISO8601 &quot;yyyy-mm-ddThh:mm:ss.sss&quot; date format which is detailed in the write_date_time() method.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'date',
            criteria =&gt; 'greater than',
            value    =&gt; '2011-01-01T',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'time_period'</h3>
<p>The &quot;time_period&quot; type is used to specify Excel's &quot;Dates Occurring&quot; style conditional format.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'time_period',
            criteria =&gt; 'yesterday',
            format   =&gt; $format,
        }
    );
</pre>
<p>The period is set in the &quot;criteria&quot; and can have one of the following values:</p>

<pre>        criteria =&gt; 'yesterday',
        criteria =&gt; 'today',
        criteria =&gt; 'last 7 days',
        criteria =&gt; 'last week',
        criteria =&gt; 'this week',
        criteria =&gt; 'next week',
        criteria =&gt; 'last month',
        criteria =&gt; 'this month',
        criteria =&gt; 'next month'
</pre> <h3>type =&gt; 'text'</h3>
<p>The &quot;text&quot; type is used to specify Excel's &quot;Specific Text&quot; style conditional format. It is used to do simple string matching using the &quot;criteria&quot; and &quot;value&quot; parameters:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'text',
            criteria =&gt; 'containing',
            value    =&gt; 'foo',
            format   =&gt; $format,
        }
    );
</pre>
<p>The &quot;criteria&quot; can have one of the following values:</p>

<pre>    criteria =&gt; 'containing',
    criteria =&gt; 'not containing',
    criteria =&gt; 'begins with',
    criteria =&gt; 'ends with',
</pre>
<p>The &quot;value&quot; parameter should be a string or single character.</p> <h3>type =&gt; 'average'</h3>
<p>The &quot;average&quot; type is used to specify Excel's &quot;Average&quot; style conditional format.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'average',
            criteria =&gt; 'above',
            format   =&gt; $format,
        }
    );
</pre>
<p>The type of average for the conditional format range is specified by the &quot;criteria&quot;:</p>

<pre>    criteria =&gt; 'above',
    criteria =&gt; 'below',
    criteria =&gt; 'equal or above',
    criteria =&gt; 'equal or below',
    criteria =&gt; '1 std dev above',
    criteria =&gt; '1 std dev below',
    criteria =&gt; '2 std dev above',
    criteria =&gt; '2 std dev below',
    criteria =&gt; '3 std dev above',
    criteria =&gt; '3 std dev below',
</pre> <h3>type =&gt; 'duplicate'</h3>
<p>The &quot;duplicate&quot; type is used to highlight duplicate cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'duplicate',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'unique'</h3>
<p>The &quot;unique&quot; type is used to highlight unique cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'unique',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'top'</h3>
<p>The &quot;top&quot; type is used to specify the top &quot;n&quot; values by number or percentage in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'top',
            value    =&gt; 10,
            format   =&gt; $format,
        }
    );
</pre>
<p>The &quot;criteria&quot; can be used to indicate that a percentage condition is required:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'top',
            value    =&gt; 10,
            criteria =&gt; '%',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'bottom'</h3>
<p>The &quot;bottom&quot; type is used to specify the bottom &quot;n&quot; values by number or percentage in a range.</p>
<p>It takes the same parameters as &quot;top&quot;, see above.</p> <h3>type =&gt; 'blanks'</h3>
<p>The &quot;blanks&quot; type is used to highlight blank cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'blanks',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'no_blanks'</h3>
<p>The &quot;no_blanks&quot; type is used to highlight non blank cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'no_blanks',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'errors'</h3>
<p>The &quot;errors&quot; type is used to highlight error cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'errors',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'no_errors'</h3>
<p>The &quot;no_errors&quot; type is used to highlight non error cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'no_errors',
            format   =&gt; $format,
        }
    );
</pre> <h3>type =&gt; 'formula'</h3>
<p>The &quot;formula&quot; type is used to specify a conditional format based on a user defined formula:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A4',
        {
            type     =&gt; 'formula',
            criteria =&gt; '=$A$1 &gt; 5',
            format   =&gt; $format,
        }
    );
</pre>
<p>The formula is specified in the &quot;criteria&quot;.</p> <h3>type =&gt; '2_color_scale'</h3>
<p>The &quot;2_color_scale&quot; type is used to specify Excel's &quot;2 Color Scale&quot; style conditional format.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A12',
        {
            type  =&gt; '2_color_scale',
        }
    );
</pre>
<p>This conditional type can be modified with &quot;min_type&quot;, &quot;max_type&quot;, &quot;min_value&quot;, &quot;max_value&quot;, &quot;min_color&quot; and &quot;max_color&quot;, see below.</p> <h3>type =&gt; '3_color_scale'</h3>
<p>The &quot;3_color_scale&quot; type is used to specify Excel's &quot;3 Color Scale&quot; style conditional format.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A12',
        {
            type  =&gt; '3_color_scale',
        }
    );
</pre>
<p>This conditional type can be modified with &quot;min_type&quot;, &quot;mid_type&quot;, &quot;max_type&quot;, &quot;min_value&quot;, &quot;mid_value&quot;, &quot;max_value&quot;, &quot;min_color&quot;, &quot;mid_color&quot; and &quot;max_color&quot;, see below.</p> <h3>type =&gt; 'data_bar'</h3>
<p>The &quot;data_bar&quot; type is used to specify Excel's &quot;Data Bar&quot; style conditional format.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A12',
        {
            type  =&gt; 'data_bar',
        }
    );
</pre>
<p>This data bar conditional type can be modified with the following parameters, which are explained in the sections below. These properties were available in the original xlsx file specification used in Excel 2007::</p>

<pre>    min_type
    max_type
    min_value
    max_value
    bar_color
    bar_only
</pre>
<p>In Excel 2010 additional data bar properties were added such as solid (non-gradient) bars and control over how negative values are displayed. These properties can be set using the following parameters:</p>

<pre>    bar_solid
    bar_negative_color
    bar_border_color
    bar_negative_border_color
    bar_negative_color_same
    bar_negative_border_color_same
    bar_no_border
    bar_direction
    bar_axis_position
    bar_axis_color
    data_bar_2010
</pre>
<p>Files that use these Excel 2010 properties can still be opened in Excel 2007 but the data bars will be displayed without them.</p> <h3>type =&gt; 'icon_set'</h3>
<p>The &quot;icon_set&quot; type is used to specify a conditional format with a set of icons such as traffic lights or arrows:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:C1',
        {
            type         =&gt; 'icon_set',
            icon_style   =&gt; '3_traffic_lights',
        }
    );
</pre>
<p>The icon set style is specified by the &quot;icon_style&quot; parameter. Valid options are:</p>

<pre>    3_arrows
    3_arrows_gray
    3_flags
    3_signs
    3_symbols
    3_symbols_circled
    3_traffic_lights
    3_traffic_lights_rimmed
    4_arrows
    4_arrows_gray
    4_ratings
    4_red_to_black
    4_traffic_lights
    5_arrows
    5_arrows_gray
    5_quarters
    5_ratings
</pre>
<p>The criteria, type and value of each icon can be specified using the &quot;icon&quot; array of hash refs with optional &quot;criteria&quot;, &quot;type&quot; and &quot;value&quot; parameters:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:D1',
        {
            type         =&gt; 'icon_set',
            icon_style   =&gt; '4_red_to_black',
            icons        =&gt; [ {criteria =&gt; '&gt;',  type =&gt; 'number',     value =&gt; 90},
                              {criteria =&gt; '&gt;=', type =&gt; 'percentile', value =&gt; 50},
                              {criteria =&gt; '&gt;',  type =&gt; 'percent',    value =&gt; 25},
                            ],
        }
    );
</pre>
<p>The &quot;icons criteria&quot; parameter should be either &quot;&gt;=&quot; or &quot;&gt;&quot;. The default &quot;criteria&quot; is &quot;&gt;=&quot;.</p>
<p>The &quot;icons type&quot; parameter should be one of the following values:</p>

<pre>    number
    percentile
    percent
    formula
</pre>
<p>The default &quot;type&quot; is &quot;percent&quot;.</p>
<p>The &quot;icons value&quot; parameter can be a value or formula:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:D1',
        {
            type         =&gt; 'icon_set',
            icon_style   =&gt; '4_red_to_black',
            icons        =&gt; [ {value =&gt; 90},
                              {value =&gt; 50},
                              {value =&gt; 25},
                            ],
        }
    );
</pre>
<p>Note: The &quot;icons&quot; parameters should start with the highest value and with each subsequent one being lower. The default &quot;value&quot; is &quot;(n * 100) / number_of_icons&quot;. The lowest number icon in an icon set has properties defined by Excel. Therefore in a &quot;n&quot; icon set, there is no &quot;n-1&quot; hash of parameters.</p>
<p>The order of the icons can be reversed using the &quot;reverse_icons&quot; parameter:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:C1',
        {
            type          =&gt; 'icon_set',
            icon_style    =&gt; '3_arrows',
            reverse_icons =&gt; 1,
        }
    );
</pre>
<p>The icons can be displayed without the cell value using the &quot;icons_only&quot; parameter:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:C1',
        {
            type         =&gt; 'icon_set',
            icon_style   =&gt; '3_flags',
            icons_only   =&gt; 1,
        }
    );
</pre> <h3>min_type, mid_type, max_type</h3>
<p>The &quot;min_type&quot; and &quot;max_type&quot; properties are available when the conditional formatting type is &quot;2_color_scale&quot;, &quot;3_color_scale&quot; or &quot;data_bar&quot;. The &quot;mid_type&quot; is available for &quot;3_color_scale&quot;. The properties are used as follows:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A12',
        {
            type      =&gt; '2_color_scale',
            min_type  =&gt; 'percent',
            max_type  =&gt; 'percent',
        }
    );
</pre>
<p>The available min/mid/max types are:</p>

<pre>    min        (for min_type only)
    num
    percent
    percentile
    formula
    max        (for max_type only)
</pre> <h3>min_value, mid_value, max_value</h3>
<p>The &quot;min_value&quot; and &quot;max_value&quot; properties are available when the conditional formatting type is &quot;2_color_scale&quot;, &quot;3_color_scale&quot; or &quot;data_bar&quot;. The &quot;mid_value&quot; is available for &quot;3_color_scale&quot;. The properties are used as follows:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A12',
        {
            type       =&gt; '2_color_scale',
            min_value  =&gt; 10,
            max_value  =&gt; 90,
        }
    );
</pre> <h3>min_color, mid_color, max_color, bar_color</h3>
<p>The &quot;min_color&quot; and &quot;max_color&quot; properties are available when the conditional formatting type is &quot;2_color_scale&quot;, &quot;3_color_scale&quot; or &quot;data_bar&quot;. The &quot;mid_color&quot; is available for &quot;3_color_scale&quot;. The properties are used as follows:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:A12',
        {
            type      =&gt; '2_color_scale',
            min_color =&gt; &quot;#C5D9F1&quot;,
            max_color =&gt; &quot;#538ED5&quot;,
        }
    );
</pre>
<p>The color can be specified as an Excel::Writer::XLSX color index or, more usefully, as a HTML style RGB hex number, as shown above.</p> <h3>bar_only</h3>
<p>The &quot;bar_only&quot; parameter property displays a bar data but not the data in the cells:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'D3:D14',
        {
            type     =&gt; 'data_bar',
            bar_only =&gt; 1
        }
    );
</pre> <h3>bar_solid</h3>
<p>The &quot;bar_solid&quot; parameter turns on a solid (non-gradient) fill for data bars:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'H3:H14',
        {
            type      =&gt; 'data_bar',
            bar_solid =&gt; 1
        }
    );
</pre>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_negative_color</h3>
<p>The &quot;bar_negative_color&quot; parameter is used to set the color fill for the negative portion of a data bar.</p>
<p>The color can be specified as an Excel::Writer::XLSX color index or as a HTML style RGB hex number, as shown in the other examples.</p>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_border_color</h3>
<p>The &quot;bar_border_color&quot; parameter is used to set the border color of a data bar.</p>
<p>The color can be specified as an Excel::Writer::XLSX color index or as a HTML style RGB hex number, as shown in the other examples.</p>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_negative_border_color</h3>
<p>The &quot;bar_negative_border_color&quot; parameter is used to set the border color of the negative portion of a data bar.</p>
<p>The color can be specified as an Excel::Writer::XLSX color index or as a HTML style RGB hex number, as shown in the other examples.</p>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_negative_color_same</h3>
<p>The &quot;bar_negative_color_same&quot; parameter sets the fill color for the negative portion of a data bar to be the same as the fill color for the positive portion of the data bar:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'N3:N14',
        {
            type                           =&gt; 'data_bar',
            bar_negative_color_same        =&gt; 1,
            bar_negative_border_color_same =&gt; 1
        }
    );
</pre>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_negative_border_color_same</h3>
<p>The &quot;bar_negative_border_color_same&quot; parameter sets the border color for the negative portion of a data bar to be the same as the border color for the positive portion of the data bar.</p>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_no_border</h3>
<p>The &quot;bar_no_border&quot; parameter turns off the border of a data bar.</p>
<p>Note, this property is only visible in Excel 2010 and later, however the default in Excel 2007 is not to have a border.</p> <h3>bar_direction</h3>
<p>The &quot;bar_direction&quot; parameter sets the direction for data bars. This property can be either &quot;left&quot; for left-to-right or &quot;right&quot; for right-to-left. If the property isn't set then Excel will adjust the position automatically based on the context:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'J3:J14',
        {
            type          =&gt; 'data_bar',
            bar_direction =&gt; 'right'
        }
    );
</pre>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_axis_position</h3>
<p>The &quot;bar_axis_position&quot; parameter sets the position within the cells for the axis that is shown in data bars when there are negative values to display. The property can be either &quot;middle&quot; or &quot;none&quot;. If the property isn't set then Excel will position the axis based on the range of positive and negative values.</p>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>bar_axis_color</h3>
<p>The &quot;bar_axis_color&quot; parameter sets the color for the axis that is shown in data bars when there are negative values to display.</p>
<p>The color can be specified as an Excel::Writer::XLSX color index or as a HTML style RGB hex number, as shown in the other examples.</p>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>data_bar_2010</h3>
<p>The &quot;data_bar_2010&quot; parameter sets Excel 2010 style data bars even when Excel 2010 specific properties aren't used. This can be used to create consistency across all the data bar formatting in a worksheet:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'L3:L14',
        {
            type          =&gt; 'data_bar',
            data_bar_2010 =&gt; 1
        }
    );
</pre>
<p>Note, this property is only visible in Excel 2010 and later.</p> <h3>stop_if_true</h3>
<p>The &quot;stop_if_true&quot; parameter, if set to a true value, will enable the &quot;stop if true&quot; feature on the conditional formatting rule, so that subsequent rules are not examined for any cell on which the conditions for this rule are met.</p> <h3>Conditional Formatting Examples</h3>
<p>Example 1. Highlight cells greater than an integer value.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'cell',
            criteria =&gt; 'greater than',
            value    =&gt; 5,
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 2. Highlight cells greater than a value in a reference cell.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'cell',
            criteria =&gt; 'greater than',
            value    =&gt; '$H$1',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 3. Highlight cells greater than a certain date:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'date',
            criteria =&gt; 'greater than',
            value    =&gt; '2011-01-01T',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 4. Highlight cells with a date in the last seven days:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'time_period',
            criteria =&gt; 'last 7 days',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 5. Highlight cells with strings starting with the letter &quot;b&quot;:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'text',
            criteria =&gt; 'begins with',
            value    =&gt; 'b',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 6. Highlight cells that are 1 std deviation above the average for the range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'average',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 7. Highlight duplicate cells in a range:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'duplicate',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 8. Highlight unique cells in a range.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'unique',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 9. Highlight the top 10 cells.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'top',
            value    =&gt; 10,
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 10. Highlight blank cells.</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:F10',
        {
            type     =&gt; 'blanks',
            format   =&gt; $format,
        }
    );
</pre>
<p>Example 11. Set traffic light icons in 3 cells:</p>

<pre>    $worksheet-&gt;conditional_formatting( 'A1:C1',
        {
            type         =&gt; 'icon_set',
            icon_style   =&gt; '3_traffic_lights',
        }
    );
</pre>
<p>See also the &quot;conditional_format.pl&quot; example program in &quot;EXAMPLES&quot;.</p> <h2>SPARKLINES IN EXCEL</h2>
<p>Sparklines are a feature of Excel 2010+ which allows you to add small charts to worksheet cells. These are useful for showing visual trends in data in a compact format.</p>
<p>In Excel::Writer::XLSX Sparklines can be added to cells using the add_sparkline() worksheet method:</p>

<pre>    $worksheet-&gt;add_sparkline(
        {
            location =&gt; 'F2',
            range    =&gt; 'Sheet1!A2:E2',
            type     =&gt; 'column',
            style    =&gt; 12,
        }
    );
</pre>
<p><b>Note:</b> Sparklines are a feature of Excel 2010+ only. You can write them to an XLSX file that can be read by Excel 2007 but they won't be displayed.</p> <h3>add_sparkline( { parameter =&gt; 'value', ... } )</h3>
<p>The add_sparkline() worksheet method is used to add sparklines to a cell or a range of cells.</p>
<p>The parameters to add_sparkline() must be passed in a hash ref. The main sparkline parameters are:</p>

<pre>    location        (required)
    range           (required)
    type
    style
    markers
    negative_points
    axis
    reverse
</pre>
<p>Other, less commonly used parameters are:</p>

<pre>    high_point
    low_point
    first_point
    last_point
    max
    min
    empty_cells
    show_hidden
    date_axis
    weight
    series_color
    negative_color
    markers_color
    first_color
    last_color
    high_color
    low_color
</pre>
<p>These parameters are explained in the sections below:</p> <h3>location</h3>
<p>This is the cell where the sparkline will be displayed:</p>

<pre>    location =&gt; 'F1'
</pre>
<p>The &quot;location&quot; should be a single cell. (For multiple cells see &quot;Grouped Sparklines&quot; below).</p>
<p>To specify the location in row-column notation use the xl_rowcol_to_cell() function from the Excel::Writer::XLSX::Utility module.</p>

<pre>    use Excel::Writer::XLSX::Utility ':rowcol';
    ...
    location =&gt; xl_rowcol_to_cell( 0, 5 ), # F1
</pre> <h3>range</h3>
<p>This specifies the cell data range that the sparkline will plot:</p>

<pre>    $worksheet-&gt;add_sparkline(
        {
            location =&gt; 'F1',
            range    =&gt; 'A1:E1',
        }
    );
</pre>
<p>The &quot;range&quot; should be a 2D array. (For 3D arrays of cells see &quot;Grouped Sparklines&quot; below).</p>
<p>If &quot;range&quot; is not on the same worksheet you can specify its location using the usual Excel notation:</p>

<pre>            range =&gt; 'Sheet1!A1:E1',
</pre>
<p>If the worksheet contains spaces or special characters you should quote the worksheet name in the same way that Excel does:</p>

<pre>            range =&gt; q('Monthly Data'!A1:E1),
</pre>
<p>To specify the location in row-column notation use the xl_range() or xl_range_formula() functions from the Excel::Writer::XLSX::Utility module.</p>

<pre>    use Excel::Writer::XLSX::Utility ':rowcol';
    ...
    range =&gt; xl_range( 1, 1,  0, 4 ),                   # 'A1:E1'
    range =&gt; xl_range_formula( 'Sheet1', 0, 0,  0, 4 ), # 'Sheet1!A2:E2'
</pre> <h3>type</h3>
<p>Specifies the type of sparkline. There are 3 available sparkline types:</p>

<pre>    line    (default)
    column
    win_loss
</pre>
<p>For example:</p>

<pre>    {
        location =&gt; 'F1',
        range    =&gt; 'A1:E1',
        type     =&gt; 'column',
    }
</pre> <h3>style</h3>
<p>Excel provides 36 built-in Sparkline styles in 6 groups of 6. The &quot;style&quot; parameter can be used to replicate these and should be a corresponding number from 1 .. 36.</p>

<pre>    {
        location =&gt; 'A14',
        range    =&gt; 'Sheet2!A2:J2',
        style    =&gt; 3,
    }
</pre>
<p>The style number starts in the top left of the style grid and runs left to right. The default style is 1. It is possible to override colour elements of the sparklines using the *_color parameters below.</p> <h3>markers</h3>
<p>Turn on the markers for &quot;line&quot; style sparklines.</p>

<pre>    {
        location =&gt; 'A6',
        range    =&gt; 'Sheet2!A1:J1',
        markers  =&gt; 1,
    }
</pre>
<p>Markers aren't shown in Excel for &quot;column&quot; and &quot;win_loss&quot; sparklines.</p> <h3>negative_points</h3>
<p>Highlight negative values in a sparkline range. This is usually required with &quot;win_loss&quot; sparklines.</p>

<pre>    {
        location        =&gt; 'A21',
        range           =&gt; 'Sheet2!A3:J3',
        type            =&gt; 'win_loss',
        negative_points =&gt; 1,
    }
</pre> <h3>axis</h3>
<p>Display a horizontal axis in the sparkline:</p>

<pre>    {
        location =&gt; 'A10',
        range    =&gt; 'Sheet2!A1:J1',
        axis     =&gt; 1,
    }
</pre> <h3>reverse</h3>
<p>Plot the data from right-to-left instead of the default left-to-right:</p>

<pre>    {
        location =&gt; 'A24',
        range    =&gt; 'Sheet2!A4:J4',
        type     =&gt; 'column',
        reverse  =&gt; 1,
    }
</pre> <h3>weight</h3>
<p>Adjust the default line weight (thickness) for &quot;line&quot; style sparklines.</p>

<pre>     weight =&gt; 0.25,
</pre>
<p>The weight value should be one of the following values allowed by Excel:</p>

<pre>    0.25  0.5   0.75
    1     1.25
    2.25
    3
    4.25
    6
</pre> <h3>high_point, low_point, first_point, last_point</h3>
<p>Highlight points in a sparkline range.</p>

<pre>        high_point  =&gt; 1,
        low_point   =&gt; 1,
        first_point =&gt; 1,
        last_point  =&gt; 1,
</pre> <h3>max, min</h3>
<p>Specify the maximum and minimum vertical axis values:</p>

<pre>        max         =&gt; 0.5,
        min         =&gt; -0.5,
</pre>
<p>As a special case you can set the maximum and minimum to be for a group of sparklines rather than one:</p>

<pre>        max         =&gt; 'group',
</pre>
<p>See &quot;Grouped Sparklines&quot; below.</p> <h3>empty_cells</h3>
<p>Define how empty cells are handled in a sparkline.</p>

<pre>    empty_cells =&gt; 'zero',
</pre>
<p>The available options are:</p>

<pre>    gaps   : show empty cells as gaps (the default).
    zero   : plot empty cells as 0.
    connect: Connect points with a line (&quot;line&quot; type  sparklines only).
</pre> <h3>show_hidden</h3>
<p>Plot data in hidden rows and columns:</p>

<pre>    show_hidden =&gt; 1,
</pre>
<p>Note, this option is off by default.</p> <h3>date_axis</h3>
<p>Specify an alternative date axis for the sparkline. This is useful if the data being plotted isn't at fixed width intervals:</p>

<pre>    {
        location  =&gt; 'F3',
        range     =&gt; 'A3:E3',
        date_axis =&gt; 'A4:E4',
    }
</pre>
<p>The number of cells in the date range should correspond to the number of cells in the data range.</p> <h3>series_color</h3>
<p>It is possible to override the colour of a sparkline style using the following parameters:</p>

<pre>    series_color
    negative_color
    markers_color
    first_color
    last_color
    high_color
    low_color
</pre>
<p>The color should be specified as a HTML style &quot;#rrggbb&quot; hex value:</p>

<pre>    {
        location     =&gt; 'A18',
        range        =&gt; 'Sheet2!A2:J2',
        type         =&gt; 'column',
        series_color =&gt; '#E965E0',
    }
</pre> <h3>Grouped Sparklines</h3>
<p>The add_sparkline() worksheet method can be used multiple times to write as many sparklines as are required in a worksheet.</p>
<p>However, it is sometimes necessary to group contiguous sparklines so that changes that are applied to one are applied to all. In Excel this is achieved by selecting a 3D range of cells for the data &quot;range&quot; and a 2D range of cells for the &quot;location&quot;.</p>
<p>In Excel::Writer::XLSX, you can simulate this by passing an array refs of values to &quot;location&quot; and &quot;range&quot;:</p>

<pre>    {
        location =&gt; [ 'A27',          'A28',          'A29'          ],
        range    =&gt; [ 'Sheet2!A5:J5', 'Sheet2!A6:J6', 'Sheet2!A7:J7' ],
        markers  =&gt; 1,
    }
</pre> <h3>Sparkline examples</h3>
<p>See the &quot;sparklines1.pl&quot; and &quot;sparklines2.pl&quot; example programs in the &quot;examples&quot; directory of the distro.</p> <h2>TABLES IN EXCEL</h2>
<p>Tables in Excel are a way of grouping a range of cells into a single entity that has common formatting or that can be referenced from formulas. Tables can have column headers, autofilters, total rows, column formulas and default formatting.</p>
<p>For more information see &quot;An Overview of Excel Tables&quot; &lt;http://office.microsoft.com/en-us/excel-help/overview-of-excel-tables-HA010048546.aspx&gt;.</p>
<p>Note, tables don't work in Excel::Writer::XLSX when set_optimization() mode in on.</p> <h3>add_table( $row1, $col1, $row2, $col2, { parameter =&gt; 'value', ... })</h3>
<p>Tables are added to a worksheet using the add_table() method:</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { %parameters } );
</pre>
<p>The data range can be specified in 'A1' or 'row/col' notation (see also the note about &quot;Cell notation&quot; for more information):</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7' );
    # Same as:
    $worksheet-&gt;add_table(  2, 1, 6, 5 );
</pre>
<p>The last parameter in add_table() should be a hash ref containing the parameters that describe the table options and data. The available parameters are:</p>

<pre>        data
        autofilter
        header_row
        banded_columns
        banded_rows
        first_column
        last_column
        style
        total_row
        columns
        name
</pre>
<p>The table parameters are detailed below. There are no required parameters and the hash ref isn't required if no options are specified.</p> <h3>data</h3>
<p>The &quot;data&quot; parameter can be used to specify the data in the cells of the table.</p>

<pre>    my $data = [
        [ 'Apples',  10000, 5000, 8000, 6000 ],
        [ 'Pears',   2000,  3000, 4000, 5000 ],
        [ 'Bananas', 6000,  6000, 6500, 6000 ],
        [ 'Oranges', 500,   300,  200,  700 ],
    ];
    $worksheet-&gt;add_table( 'B3:F7', { data =&gt; $data } );
</pre>
<p>Table data can also be written separately, as an array or individual cells.</p>

<pre>    # These two statements are the same as the single statement above.
    $worksheet-&gt;add_table( 'B3:F7' );
    $worksheet-&gt;write_col( 'B4', $data );
</pre>
<p>Writing the cell data separately is occasionally required when you need to control the &quot;write_*()&quot; method used to populate the cells or if you wish to tweak the cell formatting.</p>
<p>The &quot;data&quot; structure should be an array ref of array refs holding row data as shown above.</p> <h3>header_row</h3>
<p>The &quot;header_row&quot; parameter can be used to turn on or off the header row in the table. It is on by default.</p>

<pre>    $worksheet-&gt;add_table( 'B4:F7', { header_row =&gt; 0 } ); # Turn header off.
</pre>
<p>The header row will contain default captions such as &quot;Column 1&quot;, &quot;Column 2&quot;, etc. These captions can be overridden using the &quot;columns&quot; parameter below.</p> <h3>autofilter</h3>
<p>The &quot;autofilter&quot; parameter can be used to turn on or off the autofilter in the header row. It is on by default.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { autofilter =&gt; 0 } ); # Turn autofilter off.
</pre>
<p>The &quot;autofilter&quot; is only shown if the &quot;header_row&quot; is on. Filters within the table are not supported.</p> <h3>banded_rows</h3>
<p>The &quot;banded_rows&quot; parameter can be used to used to create rows of alternating colour in the table. It is on by default.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { banded_rows =&gt; 0 } );
</pre> <h3>banded_columns</h3>
<p>The &quot;banded_columns&quot; parameter can be used to used to create columns of alternating colour in the table. It is off by default.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { banded_columns =&gt; 1 } );
</pre> <h3>first_column</h3>
<p>The &quot;first_column&quot; parameter can be used to highlight the first column of the table. The type of highlighting will depend on the &quot;style&quot; of the table. It may be bold text or a different colour. It is off by default.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { first_column =&gt; 1 } );
</pre> <h3>last_column</h3>
<p>The &quot;last_column&quot; parameter can be used to highlight the last column of the table. The type of highlighting will depend on the &quot;style&quot; of the table. It may be bold text or a different colour. It is off by default.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { last_column =&gt; 1 } );
</pre> <h3>style</h3>
<p>The &quot;style&quot; parameter can be used to set the style of the table. Standard Excel table format names should be used (with matching capitalisation):</p>

<pre>    $worksheet11-&gt;add_table(
        'B3:F7',
        {
            data      =&gt; $data,
            style     =&gt; 'Table Style Light 11',
        }
    );
</pre>
<p>The default table style is 'Table Style Medium 9'.</p>
<p>You can also turn the table style off by setting it to 'None':</p>

<pre>    $worksheet11-&gt;add_table( 'B3:F7', { style =&gt; 'None' } );
</pre> <h3>name</h3>
<p>By default tables are named &quot;Table1&quot;, &quot;Table2&quot;, etc. The &quot;name&quot; parameter can be used to set the name of the table:</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { name =&gt; 'SalesData' } );
</pre>
<p>If you override the table name you must ensure that it doesn't clash with an existing table name and that it follows Excel's requirements for table names &lt;http://office.microsoft.com/en-001/excel-help/define-and-use-names-in-formulas-HA010147120.aspx#BMsyntax_rules_for_names&gt;.</p>
<p>If you need to know the name of the table, for example to use it in a formula, you can get it as follows:</p>

<pre>    my $table      = $worksheet2-&gt;add_table( 'B3:F7' );
    my $table_name = $table-&gt;{_name};
</pre> <h3>total_row</h3>
<p>The &quot;total_row&quot; parameter can be used to turn on the total row in the last row of a table. It is distinguished from the other rows by a different formatting and also with dropdown &quot;SUBTOTAL&quot; functions.</p>

<pre>    $worksheet-&gt;add_table( 'B3:F7', { total_row =&gt; 1 } );
</pre>
<p>The default total row doesn't have any captions or functions. These must by specified via the &quot;columns&quot; parameter below.</p> <h3>columns</h3>
<p>The &quot;columns&quot; parameter can be used to set properties for columns within the table.</p>
<p>The sub-properties that can be set are:</p>

<pre>    header
    formula
    total_string
    total_function
    total_value
    format
    header_format
</pre>
<p>The column data must be specified as an array ref of hash refs. For example to override the default 'Column n' style table headers:</p>

<pre>    $worksheet-&gt;add_table(
        'B3:F7',
        {
            data    =&gt; $data,
            columns =&gt; [
                { header =&gt; 'Product' },
                { header =&gt; 'Quarter 1' },
                { header =&gt; 'Quarter 2' },
                { header =&gt; 'Quarter 3' },
                { header =&gt; 'Quarter 4' },
            ]
        }
    );
</pre>
<p>If you don't wish to specify properties for a specific column you pass an empty hash ref and the defaults will be applied:</p>

<pre>            ...
            columns =&gt; [
                { header =&gt; 'Product' },
                { header =&gt; 'Quarter 1' },
                { },                        # Defaults to 'Column 3'.
                { header =&gt; 'Quarter 3' },
                { header =&gt; 'Quarter 4' },
            ]
            ...
</pre>
<p>Column formulas can by applied using the &quot;formula&quot; column property:</p>

<pre>    $worksheet8-&gt;add_table(
        'B3:G7',
        {
            data    =&gt; $data,
            columns =&gt; [
                { header =&gt; 'Product' },
                { header =&gt; 'Quarter 1' },
                { header =&gt; 'Quarter 2' },
                { header =&gt; 'Quarter 3' },
                { header =&gt; 'Quarter 4' },
                {
                    header  =&gt; 'Year',
                    formula =&gt; '=SUM(Table8[@[Quarter 1]:[Quarter 4]])'
                },
            ]
        }
    );
</pre>
<p>The Excel 2007 &quot;[#This Row]&quot; and Excel 2010 &quot;@&quot; structural references are supported within the formula.</p>
<p>As stated above the &quot;total_row&quot; table parameter turns on the &quot;Total&quot; row in the table but it doesn't populate it with any defaults. Total captions and functions must be specified via the &quot;columns&quot; property and the &quot;total_string&quot;, &quot;total_function&quot; and &quot;total_value&quot; sub properties:</p>

<pre>    $worksheet10-&gt;add_table(
        'B3:F8',
        {
            data      =&gt; $data,
            total_row =&gt; 1,
            columns   =&gt; [
                { header =&gt; 'Product',   total_string   =&gt; 'Totals' },
                { header =&gt; 'Quarter 1', total_function =&gt; 'sum' },
                { header =&gt; 'Quarter 2', total_function =&gt; 'sum' },
                { header =&gt; 'Quarter 3', total_function =&gt; 'sum' },
                { header =&gt; 'Quarter 4', total_function =&gt; 'sum' },
            ]
        }
    );
</pre>
<p>The supported totals row &quot;SUBTOTAL&quot; functions are:</p>

<pre>        average
        count_nums
        count
        max
        min
        std_dev
        sum
        var
</pre>
<p>User defined functions or formulas aren't supported.</p>
<p>It is also possible to set a calculated value for the &quot;total_function&quot; using the &quot;total_value&quot; sub property. This is only necessary when creating workbooks for applications that cannot calculate the value of formulas automatically. This is similar to setting the &quot;value&quot; optional property in write_formula():</p>

<pre>    $worksheet10-&gt;add_table(
        'B3:F8',
        {
            data      =&gt; $data,
            total_row =&gt; 1,
            columns   =&gt; [
                { total_string   =&gt; 'Totals' },
                { total_function =&gt; 'sum', total_value =&gt; 100 },
                { total_function =&gt; 'sum', total_value =&gt; 200 },
                { total_function =&gt; 'sum', total_value =&gt; 100 },
                { total_function =&gt; 'sum', total_value =&gt; 400 },
            ]
        }
    );
</pre>
<p>Formatting can also be applied to columns, to the column data using &quot;format&quot; and to the header using &quot;header_format&quot;:</p>

<pre>    my $currency_format = $workbook-&gt;add_format( num_format =&gt; '$#,##0' );
    $worksheet-&gt;add_table(
        'B3:D8',
        {
            data      =&gt; $data,
            total_row =&gt; 1,
            columns   =&gt; [
                { header =&gt; 'Product', total_string =&gt; 'Totals' },
                {
                    header         =&gt; 'Quarter 1',
                    total_function =&gt; 'sum',
                    format         =&gt; $currency_format,
                },
                {
                    header         =&gt; 'Quarter 2',
                    header_format  =&gt; $bold,
                    total_function =&gt; 'sum',
                    format         =&gt; $currency_format,
                },
            ]
        }
    );
</pre>
<p>Standard Excel::Writer::XLSX format objects can be used. However, they should be limited to numerical formats for the columns and simple formatting like text wrap for the headers. Overriding other table formatting may produce inconsistent results.</p> <h2>FORMULAS AND FUNCTIONS IN EXCEL</h2> <h3>Introduction</h3>
<p>The following is a brief introduction to formulas and functions in Excel and Excel::Writer::XLSX.</p>
<p>A formula is a string that begins with an equals sign:</p>

<pre>    '=A1+B1'
    '=AVERAGE(1, 2, 3)'
</pre>
<p>The formula can contain numbers, strings, boolean values, cell references, cell ranges and functions. Named ranges are not supported. Formulas should be written as they appear in Excel, that is cells and functions must be in uppercase.</p>
<p>Cells in Excel are referenced using the A1 notation system where the column is designated by a letter and the row by a number. Columns range from A to XFD i.e. 0 to 16384, rows range from 1 to 1048576. The &quot;Excel::Writer::XLSX::Utility&quot; module that is included in the distro contains helper functions for dealing with A1 notation, for example:</p>

<pre>    use Excel::Writer::XLSX::Utility;
    ( $row, $col ) = xl_cell_to_rowcol( 'C2' );    # (1, 2)
    $str = xl_rowcol_to_cell( 1, 2 );              # C2
</pre>
<p>The Excel &quot;$&quot; notation in cell references is also supported. This allows you to specify whether a row or column is relative or absolute. This only has an effect if the cell is copied. The following examples show relative and absolute values.</p>

<pre>    '=A1'   # Column and row are relative
    '=$A1'  # Column is absolute and row is relative
    '=A$1'  # Column is relative and row is absolute
    '=$A$1' # Column and row are absolute
</pre>
<p>Formulas can also refer to cells in other worksheets of the current workbook. For example:</p>

<pre>    '=Sheet2!A1'
    '=Sheet2!A1:A5'
    '=Sheet2:Sheet3!A1'
    '=Sheet2:Sheet3!A1:A5'
    q{='Test Data'!A1}
    q{='Test Data1:Test Data2'!A1}
</pre>
<p>The sheet reference and the cell reference are separated by &quot;!&quot; the exclamation mark symbol. If worksheet names contain spaces, commas or parentheses then Excel requires that the name is enclosed in single quotes as shown in the last two examples above. In order to avoid using a lot of escape characters you can use the quote operator &quot;q{}&quot; to protect the quotes. See &quot;perlop&quot; in the main Perl documentation. Only valid sheet names that have been added using the add_worksheet() method can be used in formulas. You cannot reference external workbooks.</p>
<p>The following table lists the operators that are available in Excel's formulas. The majority of the operators are the same as Perl's, differences are indicated:</p>

<pre>    Arithmetic operators:
    =====================
    Operator  Meaning                   Example
       +      Addition                  1+2
       -      Subtraction               2-1
       *      Multiplication            2*3
       /      Division                  1/4
       ^      Exponentiation            2^3      # Equivalent to **
       -      Unary minus               -(1+2)
       %      Percent (Not modulus)     13%
    Comparison operators:
    =====================
    Operator  Meaning                   Example
        =     Equal to                  A1 =  B1 # Equivalent to ==
        &lt;&gt;    Not equal to              A1 &lt;&gt; B1 # Equivalent to !=
        &gt;     Greater than              A1 &gt;  B1
        &lt;     Less than                 A1 &lt;  B1
        &gt;=    Greater than or equal to  A1 &gt;= B1
        &lt;=    Less than or equal to     A1 &lt;= B1
    String operator:
    ================
    Operator  Meaning                   Example
        &amp;     Concatenation             &quot;Hello &quot; &amp; &quot;World!&quot; # [1]
    Reference operators:
    ====================
    Operator  Meaning                   Example
        :     Range operator            A1:A4               # [2]
        ,     Union operator            SUM(1, 2+2, B3)     # [3]
    Notes:
    [1]: Equivalent to &quot;Hello &quot; . &quot;World!&quot; in Perl.
    [2]: This range is equivalent to cells A1, A2, A3 and A4.
    [3]: The comma behaves like the list separator in Perl.
</pre>
<p>The range and comma operators can have different symbols in non-English versions of Excel, see below.</p>
<p>For a general introduction to Excel's formulas and an explanation of the syntax of the function refer to the Excel help files or the following: &lt;http://office.microsoft.com/en-us/assistance/CH062528031033.aspx&gt;.</p>
<p>In most cases a formula in Excel can be used directly in the &quot;write_formula&quot; method. However, there are a few potential issues and differences that the user should be aware of. These are explained in the following sections.</p> <h3>Non US Excel functions and syntax</h3>
<p>Excel stores formulas in the format of the US English version, regardless of the language or locale of the end-user's version of Excel. Therefore all formula function names written using Excel::Writer::XLSX must be in English:</p>

<pre>    worksheet-&gt;write_formula('A1', '=SUM(1, 2, 3)');   # OK
    worksheet-&gt;write_formula('A2', '=SOMME(1, 2, 3)'); # French. Error on load.
</pre>
<p>Also, formulas must be written with the US style separator/range operator which is a comma (not semi-colon). Therefore a formula with multiple values should be written as follows:</p>

<pre>    worksheet-&gt;write_formula('A1', '=SUM(1, 2, 3)'); # OK
    worksheet-&gt;write_formula('A2', '=SUM(1; 2; 3)'); # Semi-colon. Error on load.
</pre>
<p>If you have a non-English version of Excel you can use the following multi-lingual Formula Translator (&lt;http://en.excel-translator.de/language/&gt;) to help you convert the formula. It can also replace semi-colons with commas.</p> <h3>Formulas added in Excel 2010 and later</h3>
<p>Excel 2010 and later added functions which weren't defined in the original file specification. These functions are referred to by Microsoft as <i>future</i> functions. Examples of these functions are &quot;ACOT&quot;, &quot;CHISQ.DIST.RT&quot; , &quot;CONFIDENCE.NORM&quot;, &quot;STDEV.P&quot;, &quot;STDEV.S&quot; and &quot;WORKDAY.INTL&quot;.</p>
<p>When written using write_formula() these functions need to be fully qualified with a &quot;_xlfn.&quot; (or other) prefix as they are shown the list below. For example:</p>

<pre>    worksheet-&gt;write_formula('A1', '=_xlfn.STDEV.S(B1:B10)')
</pre>
<p>They will appear without the prefix in Excel.</p>
<p>The following list is taken from the MS XLSX extensions documentation on future functions: &lt;http://msdn.microsoft.com/en-us/library/dd907480%28v=office.12%29.aspx&gt;:</p>

<pre>    _xlfn.ACOT
    _xlfn.ACOTH
    _xlfn.AGGREGATE
    _xlfn.ARABIC
    _xlfn.ARRAYTOTEXT
    _xlfn.BASE
    _xlfn.BETA.DIST
    _xlfn.BETA.INV
    _xlfn.BINOM.DIST
    _xlfn.BINOM.DIST.RANGE
    _xlfn.BINOM.INV
    _xlfn.BITAND
    _xlfn.BITLSHIFT
    _xlfn.BITOR
    _xlfn.BITRSHIFT
    _xlfn.BITXOR
    _xlfn.CEILING.MATH
    _xlfn.CEILING.PRECISE
    _xlfn.CHISQ.DIST
    _xlfn.CHISQ.DIST.RT
    _xlfn.CHISQ.INV
    _xlfn.CHISQ.INV.RT
    _xlfn.CHISQ.TEST
    _xlfn.COMBINA
    _xlfn.CONCAT
    _xlfn.CONFIDENCE.NORM
    _xlfn.CONFIDENCE.T
    _xlfn.COT
    _xlfn.COTH
    _xlfn.COVARIANCE.P
    _xlfn.COVARIANCE.S
    _xlfn.CSC
    _xlfn.CSCH
    _xlfn.DAYS
    _xlfn.DECIMAL
    ECMA.CEILING
    _xlfn.ERF.PRECISE
    _xlfn.ERFC.PRECISE
    _xlfn.EXPON.DIST
    _xlfn.F.DIST
    _xlfn.F.DIST.RT
    _xlfn.F.INV
    _xlfn.F.INV.RT
    _xlfn.F.TEST
    _xlfn.FILTERXML
    _xlfn.FLOOR.MATH
    _xlfn.FLOOR.PRECISE
    _xlfn.FORECAST.ETS
    _xlfn.FORECAST.ETS.CONFINT
    _xlfn.FORECAST.ETS.SEASONALITY
    _xlfn.FORECAST.ETS.STAT
    _xlfn.FORECAST.LINEAR
    _xlfn.FORMULATEXT
    _xlfn.GAMMA
    _xlfn.GAMMA.DIST
    _xlfn.GAMMA.INV
    _xlfn.GAMMALN.PRECISE
    _xlfn.GAUSS
    _xlfn.HYPGEOM.DIST
    _xlfn.IFNA
    _xlfn.IFS
    _xlfn.IMAGE
    _xlfn.IMCOSH
    _xlfn.IMCOT
    _xlfn.IMCSC
    _xlfn.IMCSCH
    _xlfn.IMSEC
    _xlfn.IMSECH
    _xlfn.IMSINH
    _xlfn.IMTAN
    _xlfn.ISFORMULA
    ISO.CEILING
    _xlfn.ISOMITTED
    _xlfn.ISOWEEKNUM
    _xlfn.LET
    _xlfn.LOGNORM.DIST
    _xlfn.LOGNORM.INV
    _xlfn.MAXIFS
    _xlfn.MINIFS
    _xlfn.MODE.MULT
    _xlfn.MODE.SNGL
    _xlfn.MUNIT
    _xlfn.NEGBINOM.DIST
    NETWORKDAYS.INTL
    _xlfn.NORM.DIST
    _xlfn.NORM.INV
    _xlfn.NORM.S.DIST
    _xlfn.NORM.S.INV
    _xlfn.NUMBERVALUE
    _xlfn.PDURATION
    _xlfn.PERCENTILE.EXC
    _xlfn.PERCENTILE.INC
    _xlfn.PERCENTRANK.EXC
    _xlfn.PERCENTRANK.INC
    _xlfn.PERMUTATIONA
    _xlfn.PHI
    _xlfn.POISSON.DIST
    _xlfn.QUARTILE.EXC
    _xlfn.QUARTILE.INC
    _xlfn.QUERYSTRING
    _xlfn.RANK.AVG
    _xlfn.RANK.EQ
    _xlfn.RRI
    _xlfn.SEC
    _xlfn.SECH
    _xlfn.SHEET
    _xlfn.SHEETS
    _xlfn.SKEW.P
    _xlfn.STDEV.P
    _xlfn.STDEV.S
    _xlfn.T.DIST
    _xlfn.T.DIST.2T
    _xlfn.T.DIST.RT
    _xlfn.T.INV
    _xlfn.T.INV.2T
    _xlfn.T.TEST
    _xlfn.TEXTAFTER
    _xlfn.TEXTBEFORE
    _xlfn.TEXTJOIN
    _xlfn.UNICHAR
    _xlfn.UNICODE
    _xlfn.VALUETOTEXT
    _xlfn.VAR.P
    _xlfn.VAR.S
    _xlfn.WEBSERVICE
    _xlfn.WEIBULL.DIST
    WORKDAY.INTL
    _xlfn.XMATCH
    _xlfn.XOR
    _xlfn.Z.TEST
</pre> <h3>Using Tables in Formulas</h3>
<p>Worksheet tables can be added with Excel::Writer::XLSX using the add_table() method:</p>

<pre>    worksheet-&gt;add_table('B3:F7', {options});
</pre>
<p>By default tables are named &quot;Table1&quot;, &quot;Table2&quot;, etc., in the order that they are added. However it can also be set by the user using the &quot;name&quot; parameter:</p>

<pre>    worksheet-&gt;add_table('B3:F7', {'name': 'SalesData'});
</pre>
<p>If you need to know the name of the table, for example to use it in a formula, you can get it as follows:</p>

<pre>    table = worksheet-&gt;add_table('B3:F7');
    table_name = table-&gt;{_name};
</pre>
<p>When used in a formula a table name such as &quot;TableX&quot; should be referred to as &quot;TableX[]&quot; (like a Perl array):</p>

<pre>    worksheet-&gt;write_formula('A5', '=VLOOKUP(&quot;Sales&quot;, Table1[], 2, FALSE');
</pre> <h3>Dealing with #NAME? errors</h3>
<p>If there is an error in the syntax of a formula it is usually displayed in Excel as &quot;#NAME?&quot;. If you encounter an error like this you can debug it as follows:</p>
<dl> 
<dt>1. Ensure the formula is valid in Excel by copying and pasting it into a cell. Note, this should be done in Excel and not other applications such as OpenOffice or LibreOffice since they may have slightly different syntax.</dt> 
 
<dt>2. Ensure the formula is using comma separators instead of semi-colons, see &quot;Non US Excel functions and syntax&quot; above.</dt> 
 
<dt>3. Ensure the formula is in English, see &quot;Non US Excel functions and syntax&quot; above.</dt> 
 
<dt>4. Ensure that the formula doesn't contain an Excel 2010+ future function as listed in &quot;Formulas added in Excel 2010 and later&quot; above. If it does then ensure that the correct prefix is used.</dt> 

</dl>
<p>Finally if you have completed all the previous steps and still get a &quot;#NAME?&quot; error you can examine a valid Excel file to see what the correct syntax should be. To do this you should create a valid formula in Excel and save the file. You can then examine the XML in the unzipped file.</p>
<p>The following shows how to do that using Linux &quot;unzip&quot; and libxml's xmllint &lt;http://xmlsoft.org/xmllint.html&gt; to format the XML for clarity:</p>

<pre>    $ unzip myfile.xlsx -d myfile
    $ xmllint --format myfile/xl/worksheets/sheet1.xml | grep '&lt;f&gt;'
            &lt;f&gt;SUM(1, 2, 3)&lt;/f&gt;
</pre> <h3>Formula Results</h3>
<p>Excel::Writer::XLSX doesn't calculate the result of a formula and instead stores the value 0 as the formula result. It then sets a global flag in the XLSX file to say that all formulas and functions should be recalculated when the file is opened.</p>
<p>This is the method recommended in the Excel documentation and in general it works fine with spreadsheet applications. However, applications that don't have a facility to calculate formulas will only display the 0 results. Examples of such applications are Excel Viewer, PDF Converters, and some mobile device applications.</p>
<p>If required, it is also possible to specify the calculated result of the formula using the optional last &quot;value&quot; parameter in &quot;write_formula&quot;:</p>

<pre>    worksheet-&gt;write_formula('A1', '=2+2', num_format, 4);
</pre>
<p>The &quot;value&quot; parameter can be a number, a string, a boolean sting ('TRUE' or 'FALSE') or one of the following Excel error codes:</p>

<pre>    #DIV/0!
    #N/A
    #NAME?
    #NULL!
    #NUM!
    #REF!
    #VALUE!
</pre>
<p>It is also possible to specify the calculated result of an array formula created with &quot;write_array_formula&quot;:</p>

<pre>    # Specify the result for a single cell range.
    worksheet-&gt;write_array_formula('A1:A1', '{=SUM(B1:C1*B2:C2)}', format, 2005);
</pre>
<p>However, using this parameter only writes a single value to the upper left cell in the result array. For a multi-cell array formula where the results are required, the other result values can be specified by using write_number() to write to the appropriate cell:</p>

<pre>    # Specify the results for a multi cell range.
    worksheet-&gt;write_array_formula('A1:A3', '{=TREND(C1:C3,B1:B3)}', format, 15);
    worksheet-&gt;write_number('A2', 12, format);
    worksheet-&gt;write_number('A3', 14, format);
</pre> <h2>WORKING WITH VBA MACROS</h2>
<p>An Excel &quot;xlsm&quot; file is exactly the same as a &quot;xlsx&quot; file except that is includes an additional &quot;vbaProject.bin&quot; file which contains functions and/or macros. Excel uses a different extension to differentiate between the two file formats since files containing macros are usually subject to additional security checks.</p>
<p>The &quot;vbaProject.bin&quot; file is a binary OLE COM container. This was the format used in older &quot;xls&quot; versions of Excel prior to Excel 2007. Unlike all of the other components of an xlsx/xlsm file the data isn't stored in XML format. Instead the functions and macros as stored as pre-parsed binary format. As such it wouldn't be feasible to define macros and create a &quot;vbaProject.bin&quot; file from scratch (at least not in the remaining lifespan and interest levels of the author).</p>
<p>Instead a workaround is used to extract &quot;vbaProject.bin&quot; files from existing xlsm files and then add these to Excel::Writer::XLSX files.</p> <h3>The extract_vba utility</h3>
<p>The &quot;extract_vba&quot; utility is used to extract the &quot;vbaProject.bin&quot; binary from an Excel 2007+ xlsm file. The utility is included in the Excel::Writer::XLSX bin directory and is also installed as a standalone executable file:</p>

<pre>    $ extract_vba macro_file.xlsm
    Extracted: vbaProject.bin
</pre> <h3>Adding the VBA macros to a Excel::Writer::XLSX file</h3>
<p>Once the &quot;vbaProject.bin&quot; file has been extracted it can be added to the Excel::Writer::XLSX workbook using the add_vba_project() method:</p>

<pre>    $workbook-&gt;add_vba_project( './vbaProject.bin' );
</pre>
<p>If the VBA file contains functions you can then refer to them in calculations using &quot;write_formula&quot;:</p>

<pre>    $worksheet-&gt;write_formula( 'A1', '=MyMortgageCalc(200000, 25)' );
</pre>
<p>Excel files that contain functions and macros should use an &quot;xlsm&quot; extension or else Excel will complain and possibly not open the file:</p>

<pre>    my $workbook  = Excel::Writer::XLSX-&gt;new( 'file.xlsm' );
</pre>
<p>It is also possible to assign a macro to a button that is inserted into a worksheet using the insert_button() method:</p>

<pre>    my $workbook  = Excel::Writer::XLSX-&gt;new( 'file.xlsm' );
    ...
    $workbook-&gt;add_vba_project( './vbaProject.bin' );
    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'my_macro' } );
</pre>
<p>It may be necessary to specify a more explicit macro name prefixed by the workbook VBA name as follows:</p>

<pre>    $worksheet-&gt;insert_button( 'C2', { macro =&gt; 'ThisWorkbook.my_macro' } );
</pre>
<p>See the &quot;macros.pl&quot; from the examples directory for a working example.</p>
<p>Note: Button is the only VBA Control supported by Excel::Writer::XLSX. Due to the large effort in implementation (1+ man months) it is unlikely that any other form elements will be added in the future.</p> <h3>Setting the VBA codenames</h3>
<p>VBA macros generally refer to workbook and worksheet objects. If the VBA codenames aren't specified then Excel::Writer::XLSX will use the Excel defaults of &quot;ThisWorkbook&quot; and &quot;Sheet1&quot;, &quot;Sheet2&quot; etc.</p>
<p>If the macro uses other codenames you can set them using the workbook and worksheet set_vba_name() methods as follows:</p>

<pre>      $workbook-&gt;set_vba_name( 'MyWorkbook' );
      $worksheet-&gt;set_vba_name( 'MySheet' );
</pre>
<p>You can find the names that are used in the VBA editor or by unzipping the &quot;xlsm&quot; file and grepping the files. The following shows how to do that using libxml's xmllint &lt;http://xmlsoft.org/xmllint.html&gt; to format the XML for clarity:</p>

<pre>    $ unzip myfile.xlsm -d myfile
    $ xmllint --format `find myfile -name &quot;*.xml&quot; | xargs` | grep &quot;Pr.*codeName&quot;
      &lt;workbookPr codeName=&quot;MyWorkbook&quot; defaultThemeVersion=&quot;124226&quot;/&gt;
      &lt;sheetPr codeName=&quot;MySheet&quot;/&gt;
</pre>
<p>Note: This step is particularly important for macros created with non-English versions of Excel.</p> <h3>What to do if it doesn't work</h3>
<p>This feature should be considered experimental and there is no guarantee that it will work in all cases. Some effort may be required and some knowledge of VBA will certainly help. If things don't work out here are some things to try:</p>
<ul> <li>Start with a simple macro file, ensure that it works and then add complexity.</li> <li>Try to extract the macros from an Excel 2007 file. The method should work with macros from later versions (it was also tested with Excel 2010 macros). However there may be features in the macro files of more recent version of Excel that aren't backward compatible.</li> <li>Check the code names that macros use to refer to the workbook and worksheets (see the previous section above). In general VBA uses a code name of &quot;ThisWorkbook&quot; to refer to the current workbook and the sheet name (such as &quot;Sheet1&quot;) to refer to the worksheets. These are the defaults used by Excel::Writer::XLSX. If the macro uses other names then you can specify these using the workbook and worksheet set_vba_name() methods:  <pre>      $workbook&gt;set_vba_name( 'MyWorkbook' );
      $worksheet-&gt;set_vba_name( 'MySheet' );
    </pre> </li>
</ul> <h2>EXAMPLES</h2>
<p>See Excel::Writer::XLSX::Examples for a full list of examples.</p> <h3>Example 1</h3>
<p>The following example shows some of the basic features of Excel::Writer::XLSX.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    # Create a new workbook called simple.xlsx and add a worksheet
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'simple.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # The general syntax is write($row, $column, $token). Note that row and
    # column are zero indexed
    # Write some text
    $worksheet-&gt;write( 0, 0, 'Hi Excel!' );
    # Write some numbers
    $worksheet-&gt;write( 2, 0, 3 );
    $worksheet-&gt;write( 3, 0, 3.00000 );
    $worksheet-&gt;write( 4, 0, 3.00001 );
    $worksheet-&gt;write( 5, 0, 3.14159 );
    # Write some formulas
    $worksheet-&gt;write( 7, 0, '=A3 + A6' );
    $worksheet-&gt;write( 8, 0, '=IF(A5&gt;3,&quot;Yes&quot;, &quot;No&quot;)' );
    # Write a hyperlink
    my $hyperlink_format = $workbook-&gt;add_format(
        color     =&gt; 'blue',
        underline =&gt; 1,
    );
    $worksheet-&gt;write( 10, 0, 'http://www.perl.com/', $hyperlink_format );
    $workbook-&gt;close();
</pre> <h3>Example 2</h3>
<p>The following is a general example which demonstrates some features of working with multiple worksheets.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    # Create a new Excel workbook
    my $workbook = Excel::Writer::XLSX-&gt;new( 'regions.xlsx' );
    # Add some worksheets
    my $north = $workbook-&gt;add_worksheet( 'North' );
    my $south = $workbook-&gt;add_worksheet( 'South' );
    my $east  = $workbook-&gt;add_worksheet( 'East' );
    my $west  = $workbook-&gt;add_worksheet( 'West' );
    # Add a Format
    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color( 'blue' );
    # Add a caption to each worksheet
    for my $worksheet ( $workbook-&gt;sheets() ) {
        $worksheet-&gt;write( 0, 0, 'Sales', $format );
    }
    # Write some data
    $north-&gt;write( 0, 1, 200000 );
    $south-&gt;write( 0, 1, 100000 );
    $east-&gt;write( 0, 1, 150000 );
    $west-&gt;write( 0, 1, 100000 );
    # Set the active worksheet
    $south-&gt;activate();
    # Set the width of the first column
    $south-&gt;set_column( 0, 0, 20 );
    # Set the active cell
    $south-&gt;set_selection( 0, 1 );
    $workbook-&gt;close();
</pre> <h3>Example 3</h3>
<p>Example of how to add conditional formatting to an Excel::Writer::XLSX file. The example below highlights cells that have a value greater than or equal to 50 in red and cells below that value in green.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Excel::Writer::XLSX;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'conditional_format.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # This example below highlights cells that have a value greater than or
    # equal to 50 in red and cells below that value in green.
    # Light red fill with dark red text.
    my $format1 = $workbook-&gt;add_format(
        bg_color =&gt; '#FFC7CE',
        color    =&gt; '#9C0006',
    );
    # Green fill with dark green text.
    my $format2 = $workbook-&gt;add_format(
        bg_color =&gt; '#C6EFCE',
        color    =&gt; '#006100',
    );
    # Some sample data to run the conditional formatting against.
    my $data = [
        [ 34, 72,  38, 30, 75, 48, 75, 66, 84, 86 ],
        [ 6,  24,  1,  84, 54, 62, 60, 3,  26, 59 ],
        [ 28, 79,  97, 13, 85, 93, 93, 22, 5,  14 ],
        [ 27, 71,  40, 17, 18, 79, 90, 93, 29, 47 ],
        [ 88, 25,  33, 23, 67, 1,  59, 79, 47, 36 ],
        [ 24, 100, 20, 88, 29, 33, 38, 54, 54, 88 ],
        [ 6,  57,  88, 28, 10, 26, 37, 7,  41, 48 ],
        [ 52, 78,  1,  96, 26, 45, 47, 33, 96, 36 ],
        [ 60, 54,  81, 66, 81, 90, 80, 93, 12, 55 ],
        [ 70, 5,   46, 14, 71, 19, 66, 36, 41, 21 ],
    ];
    my $caption = 'Cells with values &gt;= 50 are in light red. '
      . 'Values &lt; 50 are in light green';
    # Write the data.
    $worksheet-&gt;write( 'A1', $caption );
    $worksheet-&gt;write_col( 'B3', $data );
    # Write a conditional format over a range.
    $worksheet-&gt;conditional_formatting( 'B3:K12',
        {
            type     =&gt; 'cell',
            criteria =&gt; '&gt;=',
            value    =&gt; 50,
            format   =&gt; $format1,
        }
    );
    # Write another conditional format over the same range.
    $worksheet-&gt;conditional_formatting( 'B3:K12',
        {
            type     =&gt; 'cell',
            criteria =&gt; '&lt;',
            value    =&gt; 50,
            format   =&gt; $format2,
        }
    );
    $workbook-&gt;close();
</pre> <h3>Example 4</h3>
<p>The following is a simple example of using functions.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    # Create a new workbook and add a worksheet
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'stats.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet( 'Test data' );
    # Set the column width for columns 1
    $worksheet-&gt;set_column( 0, 0, 20 );
    # Create a format for the headings
    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    # Write the sample data
    $worksheet-&gt;write( 0, 0, 'Sample', $format );
    $worksheet-&gt;write( 0, 1, 1 );
    $worksheet-&gt;write( 0, 2, 2 );
    $worksheet-&gt;write( 0, 3, 3 );
    $worksheet-&gt;write( 0, 4, 4 );
    $worksheet-&gt;write( 0, 5, 5 );
    $worksheet-&gt;write( 0, 6, 6 );
    $worksheet-&gt;write( 0, 7, 7 );
    $worksheet-&gt;write( 0, 8, 8 );
    $worksheet-&gt;write( 1, 0, 'Length', $format );
    $worksheet-&gt;write( 1, 1, 25.4 );
    $worksheet-&gt;write( 1, 2, 25.4 );
    $worksheet-&gt;write( 1, 3, 24.8 );
    $worksheet-&gt;write( 1, 4, 25.0 );
    $worksheet-&gt;write( 1, 5, 25.3 );
    $worksheet-&gt;write( 1, 6, 24.9 );
    $worksheet-&gt;write( 1, 7, 25.2 );
    $worksheet-&gt;write( 1, 8, 24.8 );
    # Write some statistical functions
    $worksheet-&gt;write( 4, 0, 'Count', $format );
    $worksheet-&gt;write( 4, 1, '=COUNT(B1:I1)' );
    $worksheet-&gt;write( 5, 0, 'Sum', $format );
    $worksheet-&gt;write( 5, 1, '=SUM(B2:I2)' );
    $worksheet-&gt;write( 6, 0, 'Average', $format );
    $worksheet-&gt;write( 6, 1, '=AVERAGE(B2:I2)' );
    $worksheet-&gt;write( 7, 0, 'Min', $format );
    $worksheet-&gt;write( 7, 1, '=MIN(B2:I2)' );
    $worksheet-&gt;write( 8, 0, 'Max', $format );
    $worksheet-&gt;write( 8, 1, '=MAX(B2:I2)' );
    $worksheet-&gt;write( 9, 0, 'Standard Deviation', $format );
    $worksheet-&gt;write( 9, 1, '=STDEV(B2:I2)' );
    $worksheet-&gt;write( 10, 0, 'Kurtosis', $format );
    $worksheet-&gt;write( 10, 1, '=KURT(B2:I2)' );
    $workbook-&gt;close();
</pre> <h3>Example 5</h3>
<p>The following example converts a tab separated file called &quot;tab.txt&quot; into an Excel file called &quot;tab.xlsx&quot;.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Excel::Writer::XLSX;
    open( TABFILE, 'tab.txt' ) or die &quot;tab.txt: $!&quot;;
    my $workbook  = Excel::Writer::XLSX-&gt;new( 'tab.xlsx' );
    my $worksheet = $workbook-&gt;add_worksheet();
    # Row and column are zero indexed
    my $row = 0;
    while ( &lt;TABFILE&gt; ) {
        chomp;
        # Split on single tab
        my @fields = split( '\t', $_ );
        my $col = 0;
        for my $token ( @fields ) {
            $worksheet-&gt;write( $row, $col, $token );
            $col++;
        }
        $row++;
    }
    $workbook-&gt;close();
</pre>
<p>NOTE: This is a simple conversion program for illustrative purposes only. For converting a CSV or Tab separated or any other type of delimited text file to Excel I recommend the more rigorous csv2xls program that is part of H.Merijn Brand's Text::CSV_XS module distro.</p>
<p>See the examples/csv2xls link here: &lt;http://search.cpan.org/~hmbrand/Text-CSV_XS/MANIFEST&gt;.</p> <h3>Additional Examples</h3>
<p>The following is a description of the example files that are provided in the standard Excel::Writer::XLSX distribution. They demonstrate the different features and options of the module. See Excel::Writer::XLSX::Examples for more details.</p>

<pre>    Getting started
    ===============
    a_simple.pl             A simple demo of some of the features.
    bug_report.pl           A template for submitting bug reports.
    demo.pl                 A demo of some of the available features.
    formats.pl              All the available formatting on several worksheets.
    regions.pl              A simple example of multiple worksheets.
    stats.pl                Basic formulas and functions.
    Intermediate
    ============
    autofit.pl              Examples of simulated worksheet autofit.
    autofilter.pl           Examples of worksheet autofilters.
    array_formula.pl        Examples of how to write array formulas.
    cgi.pl                  A simple CGI program.
    chart_area.pl           A demo of area style charts.
    chart_bar.pl            A demo of bar (vertical histogram) style charts.
    chart_column.pl         A demo of column (histogram) style charts.
    chart_line.pl           A demo of line style charts.
    chart_pie.pl            A demo of pie style charts.
    chart_doughnut.pl       A demo of doughnut style charts.
    chart_radar.pl          A demo of radar style charts.
    chart_scatter.pl        A demo of scatter style charts.
    chart_secondary_axis.pl A demo of a line chart with a secondary axis.
    chart_combined.pl       A demo of a combined column and line chart.
    chart_pareto.pl         A demo of a combined Pareto chart.
    chart_stock.pl          A demo of stock style charts.
    chart_data_table.pl     A demo of a chart with a data table on the axis.
    chart_data_tools.pl     A demo of charts with data highlighting options.
    chart_data_labels.pl    A demo of standard and custom chart data labels.
    chart_clustered.pl      A demo of a chart with a clustered axis.
    chart_styles.pl         A demo of the available chart styles.
    chart_gauge.pl          A demo of a gauge style chart.
    colors.pl               A demo of the colour palette and named colours.
    comments1.pl            Add comments to worksheet cells.
    comments2.pl            Add comments with advanced options.
    conditional_format.pl   Add conditional formats to a range of cells.
    data_validate.pl        An example of data validation and dropdown lists.
    date_time.pl            Write dates and times with write_date_time().
    defined_name.pl         Example of how to create defined names.
    diag_border.pl          A simple example of diagonal cell borders.
    dynamic_arrays.pl       Example of using new Excel 365 dynamic functions.
    embedded_images.pl      Example of embedding images in worksheet cells.
    filehandle.pl           Examples of working with filehandles.
    headers.pl              Examples of worksheet headers and footers.
    hide_row_col.pl         Example of hiding rows and columns.
    hide_sheet.pl           Simple example of hiding a worksheet.
    hyperlink1.pl           Shows how to create web hyperlinks.
    hyperlink2.pl           Examples of internal and external hyperlinks.
    indent.pl               An example of cell indentation.
    ignore_errors.pl        An example of turning off worksheet cells errors/warnings.
    lambda.pl               Example of using the Excel 365 LAMBDA() function.
    macros.pl               An example of adding macros from an existing file.
    merge1.pl               A simple example of cell merging.
    merge2.pl               A simple example of cell merging with formatting.
    merge3.pl               Add hyperlinks to merged cells.
    merge4.pl               An advanced example of merging with formatting.
    merge5.pl               An advanced example of merging with formatting.
    merge6.pl               An example of merging with Unicode strings.
    mod_perl1.pl            A simple mod_perl 1 program.
    mod_perl2.pl            A simple mod_perl 2 program.
    outline.pl              An example of outlines and grouping.
    outline_collapsed.pl    An example of collapsed outlines.
    panes.pl                An example of how to create panes.
    properties.pl           Add document properties to a workbook.
    protection.pl           Example of cell locking and formula hiding.
    rich_strings.pl         Example of strings with multiple formats.
    right_to_left.pl        Change default sheet direction to right to left.
    sales.pl                An example of a simple sales spreadsheet.
    shape1.pl               Insert shapes in worksheet.
    shape2.pl               Insert shapes in worksheet. With properties.
    shape3.pl               Insert shapes in worksheet. Scaled.
    shape4.pl               Insert shapes in worksheet. With modification.
    shape5.pl               Insert shapes in worksheet. With connections.
    shape6.pl               Insert shapes in worksheet. With connections.
    shape7.pl               Insert shapes in worksheet. One to many connections.
    shape8.pl               Insert shapes in worksheet. One to many connections.
    shape_all.pl            Demo of all the available shape and connector types.
    sparklines1.pl          Simple sparklines demo.
    sparklines2.pl          Sparklines demo showing formatting options.
    stats_ext.pl            Same as stats.pl with external references.
    stocks.pl               Demonstrates conditional formatting.
    watermark.pl            Example of how to set a watermark image for a worksheet.
    background.pl           Example of how to set the background image for a worksheet.
    tab_colors.pl           Example of how to set worksheet tab colours.
    tables.pl               Add Excel tables to a worksheet.
    write_handler1.pl       Example of extending the write() method. Step 1.
    write_handler2.pl       Example of extending the write() method. Step 2.
    write_handler3.pl       Example of extending the write() method. Step 3.
    write_handler4.pl       Example of extending the write() method. Step 4.
    write_to_scalar.pl      Example of writing an Excel file to a Perl scalar.
    Unicode
    =======
    unicode_2022_jp.pl      Japanese: ISO-2022-JP.
    unicode_8859_11.pl      Thai:     ISO-8859_11.
    unicode_8859_7.pl       Greek:    ISO-8859_7.
    unicode_big5.pl         Chinese:  BIG5.
    unicode_cp1251.pl       Russian:  CP1251.
    unicode_cp1256.pl       Arabic:   CP1256.
    unicode_cyrillic.pl     Russian:  Cyrillic.
    unicode_koi8r.pl        Russian:  KOI8-R.
    unicode_polish_utf8.pl  Polish :  UTF8.
    unicode_shift_jis.pl    Japanese: Shift JIS.
</pre> <h2>LIMITATIONS</h2>
<p>The following limits are imposed by Excel 2007+:</p>

<pre>    Description                                Limit
    --------------------------------------     ------
    Maximum number of chars in a string        32,767
    Maximum number of columns                  16,384
    Maximum number of rows                     1,048,576
    Maximum chars in a sheet name              31
    Maximum chars in a header/footer           254
    Maximum characters in hyperlink url (1)    2079
    Maximum number of unique hyperlinks (2)    65,530
</pre>
<p>(1) Versions of Excel prior to Excel 2015 limited hyperlink links and anchor/locations to 255 characters each. Versions after that support urls up to 2079 characters. Excel::Writer::XLSX versions &gt;= 1.0.2 support the new longer limit by default.</p>
<p>(2) Per worksheet. Excel allows a greater number of non-unique hyperlinks if they are contiguous and can be grouped into a single range. This isn't supported by Excel::Writer::XLSX.</p> <h2>REQUIREMENTS</h2>
<p>&lt;http://search.cpan.org/search?dist=Archive-Zip/&gt;.</p>
<p>Perl 5.8.2.</p> <h2>SPEED AND MEMORY USAGE</h2>
<p>&quot;Spreadsheet::WriteExcel&quot; was written to optimise speed and reduce memory usage. However, these design goals meant that it wasn't easy to implement features that many users requested such as writing formatting and data separately.</p>
<p>As a result &quot;Excel::Writer::XLSX&quot; takes a different design approach and holds a lot more data in memory so that it is functionally more flexible.</p>
<p>The effect of this is that Excel::Writer::XLSX is about 30% slower than Spreadsheet::WriteExcel and uses 5 times more memory.</p>
<p>In addition the extended row and column ranges in Excel 2007+ mean that it is possible to run out of memory creating large files. This was almost never an issue with Spreadsheet::WriteExcel.</p>
<p>This memory usage can be reduced almost completely by using the Workbook set_optimization() method:</p>

<pre>    $workbook-&gt;set_optimization();
</pre>
<p>The trade-off is that you won't be able to take advantage of features that manipulate cell data after it is written. One such feature is Tables.</p> <h2>DOWNLOADING</h2>
<p>The latest version of this module is always available at: &lt;http://search.cpan.org/search?dist=Excel-Writer-XLSX/&gt;.</p> <h2>INSTALLATION</h2>
<p>The module can be installed using the standard Perl procedure:</p>

<pre>            perl Makefile.PL
            make
            make test
            make install    # You may need to be sudo/root
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Filename required by Excel::Writer::XLSX-&gt;<b>new()</b></dt> 
<dd>A filename must be given in the constructor.</dd> 
<dt>Can't open filename. It may be in use or protected.</dt> 
<dd>The file cannot be opened for writing. The directory that you are writing to may be protected or the file may be in use by another program.</dd> 
<dt>Can't call method &quot;XXX&quot; on an undefined value at someprogram.pl.</dt> 
<dd>On Windows this is usually caused by the file that you are trying to create clashing with a version that is already open and locked by Excel.</dd> 
<dt>The file you are trying to open 'file.xls' is in a different format than specified by the file extension.</dt> 
<dd>This warning occurs when you create an XLSX file but give it an xls extension.</dd>
</dl> <h2>WRITING EXCEL FILES</h2>
<p>Depending on your requirements, background and general sensibilities you may prefer one of the following methods of getting data into Excel:</p>
<ul> <li>Spreadsheet::WriteExcel <p>This module is the precursor to Excel::Writer::XLSX and uses the same interface. It produces files in the Excel Biff xls format that was used in Excel versions 97-2003. These files can still be read by Excel 2007 but have some limitations in relation to the number of rows and columns that the format supports.</p> <p>Spreadsheet::WriteExcel.</p> </li> <li>Win32::OLE module and office automation <p>This requires a Windows platform and an installed copy of Excel. This is the most powerful and complete method for interfacing with Excel.</p> <p>Win32::OLE</p> </li> <li>CSV, comma separated variables or text <p>Excel will open and automatically convert files with a &quot;csv&quot; extension.</p> <p>To create CSV files refer to the Text::CSV_XS module.</p> </li> <li>DBI with DBD::ADO or DBD::ODBC <p>Excel files contain an internal index table that allows them to act like a database file. Using one of the standard Perl database modules you can connect to an Excel file as a database.</p> </li>
</ul>
<p>For other Perl-Excel modules try the following search: &lt;http://search.cpan.org/search?mode=module&amp;query=excel&gt;.</p> <h2>READING EXCEL FILES</h2>
<p>To read data from Excel files try:</p>
<ul> <li>Spreadsheet::ParseXLSX <p>A module for reading data from XLSX files. It also imports most, if not all, of the metadata to be found in Excel XLSX files. As its author describes it: &quot;This module is an adaptor for Spreadsheet::ParseExcel that reads XLSX files. For documentation about the various data that you can retrieve from these classes, please see Spreadsheet::ParseExcel, Spreadsheet::ParseExcel::Workbook, Spreadsheet::ParseExcel::Worksheet, and Spreadsheet::ParseExcel::Cell.&quot;</p> </li> <li>Spreadsheet::XLSX <p>A module for reading formatted or unformatted data from XLSX files.</p> <p>Spreadsheet::XLSX</p> </li> <li>SimpleXlsx <p>A lightweight module for reading data from XLSX files.</p> <p>SimpleXlsx</p> </li> <li>Spreadsheet::ParseExcel <p>This module can read data from an Excel XLS file but it doesn't support the XLSX format.</p> <p>Spreadsheet::ParseExcel</p> </li> <li>Win32::OLE module and office automation (reading) <p>See above.</p> </li> <li>DBI with DBD::ADO or DBD::ODBC. <p>See above.</p> </li>
</ul>
<p>For other Perl-Excel modules try the following search: &lt;http://search.cpan.org/search?mode=module&amp;query=excel&gt;.</p> <h2>BUGS</h2>
<ul> <li>Memory usage is very high for large worksheets. <p>If you run out of memory creating large worksheets use the set_optimization() method. See &quot;SPEED AND MEMORY USAGE&quot; for more information.</p> </li> <li>Perl packaging programs can't find chart modules. <p>When using Excel::Writer::XLSX charts with Perl packagers such as PAR or Cava you should explicitly include the chart that you are trying to create in your &quot;use&quot; statements. This isn't a bug as such but it might help someone from banging their head off a wall:</p>  <pre>    ...
    use Excel::Writer::XLSX;
    use Excel::Writer::XLSX::Chart::Column;
    ...
    </pre> </li>
</ul>
<p>If you wish to submit a bug report run the &quot;bug_report.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>The bug tracker is on Github: &lt;https://github.com/jmcnamara/excel-writer-xlsx/issues&gt;.</p> <h2>REPOSITORY</h2>
<p>The Excel::Writer::XLSX source code in host on github: &lt;http://github.com/jmcnamara/excel-writer-xlsx&gt;.</p> <h2>DONATIONS and SPONSORSHIP</h2>
<p>If you'd care to donate to the Excel::Writer::XLSX project or sponsor a new feature, you can do so via PayPal: &lt;http://tinyurl.com/7ayes&gt;.</p> <h2>SEE ALSO</h2>
<p>Spreadsheet::WriteExcel: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel&gt;.</p>
<p>Spreadsheet::ParseExcel: &lt;http://search.cpan.org/dist/Spreadsheet-ParseExcel&gt;.</p>
<p>Spreadsheet::XLSX: &lt;http://search.cpan.org/dist/Spreadsheet-XLSX&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The following people contributed to the debugging, testing or enhancement of Excel::Writer::XLSX:</p>
<p>Rob Messer of IntelliSurvey gave me the initial prompt to port Spreadsheet::WriteExcel to the XLSX format. IntelliSurvey (&lt;http://www.intellisurvey.com&gt;) also sponsored large files optimisations and the charting feature.</p>
<p>Bariatric Advantage (&lt;http://www.bariatricadvantage.com&gt;) sponsored work on chart formatting.</p>
<p>Eric Johnson provided the ability to use secondary axes with charts. Thanks to Foxtons (&lt;http://foxtons.co.uk&gt;) for sponsoring this work.</p>
<p>BuildFax (&lt;http://www.buildfax.com&gt;) sponsored the Tables feature and the Chart point formatting feature.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Because this software is licensed free of charge, there is no warranty for the software, to the extent permitted by applicable law. Except when otherwise stated in writing the copyright holders and/or other parties provide the software &quot;as is&quot; without warranty of any kind, either expressed or implied, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose. The entire risk as to the quality and performance of the software is with you. Should the software prove defective, you assume the cost of all necessary servicing, repair, or correction.</p>
<p>In no event unless required by applicable law or agreed to in writing will any copyright holder, or any other party who may modify and/or redistribute the software as permitted by the above licence, be liable to you for damages, including any general, special, incidental, or consequential damages arising out of the use or inability to use the software (including but not limited to loss of data or data being rendered inaccurate or losses sustained by you or third parties or a failure of the software to operate with any other software), even if such holder or other party has been advised of the possibility of such damages.</p> <h2>LICENSE</h2>
<p>Either the Perl Artistic Licence &lt;https://dev.perl.org/licenses/artistic.html&gt; or the GNU General Public License v1.0 or later &lt;https://dev.perl.org/licenses/gpl1.html&gt;.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
