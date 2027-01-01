---
title: "Spreadsheet::WriteExcel(3)"
name: "spreadsheet-writeexcel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-writeexcel/"
description: "Spreadsheet::WriteExcel – Write to a cross-platform Excel binary file."
---

<p>Spreadsheet::WriteExcel – Write to a cross-platform Excel binary file.</p> <h2>VERSION</h2>
<p>This document refers to version 2.40 of Spreadsheet::WriteExcel, released November 6, 2013.</p> <h2>SYNOPSIS</h2>
<p>To write a string, a formatted string, a number and a formula to the first worksheet in an Excel workbook called perl.xls:</p><pre><code>    use Spreadsheet::WriteExcel;
    # Create a new Excel workbook
    my $workbook = Spreadsheet::WriteExcel-&gt;new('perl.xls');
    # Add a worksheet
    $worksheet = $workbook-&gt;add_worksheet();
    #  Add and define a format
    $format = $workbook-&gt;add_format(); # Add a format
    $format-&gt;set_bold();
    $format-&gt;set_color('red');
    $format-&gt;set_align('center');
    # Write a formatted and unformatted string, row and column notation.
    $col = $row = 0;
    $worksheet-&gt;write($row, $col, 'Hi Excel!', $format);
    $worksheet-&gt;write(1,    $col, 'Hi Excel!');
    # Write a number and a formula using A1 notation
    $worksheet-&gt;write('A3', 1.2345);
    $worksheet-&gt;write('A4', '=SIN(PI()/4)');</code></pre><h2>DESCRIPTION</h2>
<p>The Spreadsheet::WriteExcel Perl module can be used to create a cross-platform Excel binary file. Multiple worksheets can be added to a workbook and formatting can be applied to cells. Text, numbers, formulas, hyperlinks, images and charts can be written to the cells.</p>
<p>The file produced by this module is compatible with Excel 97, 2000, 2002, 2003 and 2007.</p>
<p>The module will work on the majority of Windows, UNIX and Mac platforms. Generated files are also compatible with the Linux/UNIX spreadsheet applications Gnumeric and OpenOffice.org.</p>
<p>This module cannot be used to write to an existing Excel file (See &quot;MODIFYING AND REWRITING EXCEL FILES&quot;).</p>
<p><b>Note: This module is in maintenance only mode</b> and in future will only be updated with bug fixes. The newer, more feature rich and API compatible Excel::Writer::XLSX module is recommended instead. See, &quot;Migrating to Excel::Writer::XLSX&quot;.</p> <h2>QUICK START</h2>
<p>Spreadsheet::WriteExcel tries to provide an interface to as many of Excel's features as possible. As a result there is a lot of documentation to accompany the interface and it can be difficult at first glance to see what it important and what is not. So for those of you who prefer to assemble Ikea furniture first and then read the instructions, here are three easy steps:</p>
<p>1. Create a new Excel <i>workbook</i> (i.e. file) using &quot;new()&quot;.</p>
<p>2. Add a <i>worksheet</i> to the new workbook using &quot;add_worksheet()&quot;.</p>
<p>3. Write to the worksheet using &quot;write()&quot;.</p>
<p>Like this:</p>

<pre>    use Spreadsheet::WriteExcel;                             # Step 0
    my $workbook = Spreadsheet::WriteExcel-&gt;new('perl.xls'); # Step 1
    $worksheet   = $workbook-&gt;add_worksheet();               # Step 2
    $worksheet-&gt;write('A1', 'Hi Excel!');                    # Step 3
</pre>
<p>This will create an Excel file called &quot;perl.xls&quot; with a single worksheet and the text 'Hi Excel!' in the relevant cell. And that's it. Okay, so there is actually a zeroth step as well, but &quot;use module&quot; goes without saying. There are also more than 80 examples that come with the distribution and which you can use to get you started. See &quot;EXAMPLES&quot;.</p>
<p>Those of you who read the instructions first and assemble the furniture afterwards will know how to proceed. ;-)</p> <h2>WORKBOOK METHODS</h2>
<p>The Spreadsheet::WriteExcel module provides an object oriented interface to a new Excel workbook. The following methods are available through a new workbook.</p>

<pre>    new()
    add_worksheet()
    add_format()
    add_chart()
    add_chart_ext()
    close()
    compatibility_mode()
    set_properties()
    define_name()
    set_tempdir()
    set_custom_color()
    sheets()
    set_1904()
    set_codepage()
</pre>
<p>If you are unfamiliar with object oriented interfaces or the way that they are implemented in Perl have a look at &quot;perlobj&quot; and &quot;perltoot&quot; in the main Perl documentation.</p> <h3><b>new()</b></h3>
<p>A new Excel workbook is created using the &quot;new()&quot; constructor which accepts either a filename or a filehandle as a parameter. The following example creates a new Excel file based on a filename:</p>

<pre>    my $workbook  = Spreadsheet::WriteExcel-&gt;new('filename.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    $worksheet-&gt;write(0, 0, 'Hi Excel!');
</pre>
<p>Here are some other examples of using &quot;new()&quot; with filenames:</p>

<pre>    my $workbook1 = Spreadsheet::WriteExcel-&gt;new($filename);
    my $workbook2 = Spreadsheet::WriteExcel-&gt;new('/tmp/filename.xls');
    my $workbook3 = Spreadsheet::WriteExcel-&gt;new(&quot;c:\\tmp\\filename.xls&quot;);
    my $workbook4 = Spreadsheet::WriteExcel-&gt;new('c:\tmp\filename.xls');
</pre>
<p>The last two examples demonstrates how to create a file on DOS or Windows where it is necessary to either escape the directory separator &quot;\&quot; or to use single quotes to ensure that it isn't interpolated. For more information see &quot;perlfaq5: Why can't I use &quot;C:\temp\foo&quot; in DOS paths?&quot;.</p>
<p>The &quot;new()&quot; constructor returns a Spreadsheet::WriteExcel object that you can use to add worksheets and store data. It should be noted that although &quot;my&quot; is not specifically required it defines the scope of the new workbook variable and, in the majority of cases, ensures that the workbook is closed properly without explicitly calling the &quot;close()&quot; method.</p>
<p>If the file cannot be created, due to file permissions or some other reason, &quot;new&quot; will return &quot;undef&quot;. Therefore, it is good practice to check the return value of &quot;new&quot; before proceeding. As usual the Perl variable $! will be set if there is a file creation error. You will also see one of the warning messages detailed in &quot;DIAGNOSTICS&quot;:</p>

<pre>    my $workbook  = Spreadsheet::WriteExcel-&gt;new('protected.xls');
    die &quot;Problems creating new Excel file: $!&quot; unless defined $workbook;
</pre>
<p>You can also pass a valid filehandle to the &quot;new()&quot; constructor. For example in a CGI program you could do something like this:</p>

<pre>    binmode(STDOUT);
    my $workbook  = Spreadsheet::WriteExcel-&gt;new(\*STDOUT);
</pre>
<p>The requirement for &quot;binmode()&quot; is explained below.</p>
<p>See also, the &quot;cgi.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>However, this special case will not work in &quot;mod_perl&quot; programs where you will have to do something like the following:</p>

<pre>    # mod_perl 1
    ...
    tie *XLS, 'Apache';
    binmode(XLS);
    my $workbook  = Spreadsheet::WriteExcel-&gt;new(\*XLS);
    ...
    # mod_perl 2
    ...
    tie *XLS =&gt; $r;  # Tie to the Apache::RequestRec object
    binmode(*XLS);
    my $workbook  = Spreadsheet::WriteExcel-&gt;new(\*XLS);
    ...
</pre>
<p>See also, the &quot;mod_perl1.pl&quot; and &quot;mod_perl2.pl&quot; programs in the &quot;examples&quot; directory of the distro.</p>
<p>Filehandles can also be useful if you want to stream an Excel file over a socket or if you want to store an Excel file in a scalar.</p>
<p>For example here is a way to write an Excel file to a scalar with &quot;perl 5.8&quot;:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    # Requires perl 5.8 or later
    open my $fh, '&gt;', \my $str or die &quot;Failed to open filehandle: $!&quot;;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new($fh);
    my $worksheet = $workbook-&gt;add_worksheet();
    $worksheet-&gt;write(0, 0,  'Hi Excel!');
    $workbook-&gt;close();
    # The Excel file in now in $str. Remember to binmode() the output
    # filehandle before printing it.
    binmode STDOUT;
    print $str;
</pre>
<p>See also the &quot;write_to_scalar.pl&quot; and &quot;filehandle.pl&quot; programs in the &quot;examples&quot; directory of the distro.</p>
<p><b>Note about the requirement for</b> &quot;binmode()&quot;. An Excel file is comprised of binary data. Therefore, if you are using a filehandle you should ensure that you &quot;binmode()&quot; it prior to passing it to &quot;new()&quot;.You should do this regardless of whether you are on a Windows platform or not. This applies especially to users of perl 5.8 on systems where &quot;UTF-8&quot; is likely to be in operation such as RedHat Linux 9. If your program, either intentionally or not, writes &quot;UTF-8&quot; data to a filehandle that is passed to &quot;new()&quot; it will corrupt the Excel file that is created.</p>
<p>You don't have to worry about &quot;binmode()&quot; if you are using filenames instead of filehandles. Spreadsheet::WriteExcel performs the &quot;binmode()&quot; internally when it converts the filename to a filehandle. For more information about &quot;binmode()&quot; see &quot;perlfunc&quot; and &quot;perlopentut&quot; in the main Perl documentation.</p> <h3>add_worksheet($sheetname, $utf_16_be)</h3>
<p>At least one worksheet should be added to a new workbook. A worksheet is used to write data into cells:</p>

<pre>    $worksheet1 = $workbook-&gt;add_worksheet();           # Sheet1
    $worksheet2 = $workbook-&gt;add_worksheet('Foglio2');  # Foglio2
    $worksheet3 = $workbook-&gt;add_worksheet('Data');     # Data
    $worksheet4 = $workbook-&gt;add_worksheet();           # Sheet4
</pre>
<p>If $sheetname is not specified the default Excel convention will be followed, i.e. Sheet1, Sheet2, etc. The $utf_16_be parameter is optional, see below.</p>
<p>The worksheet name must be a valid Excel worksheet name, i.e. it cannot contain any of the following characters, &quot;[ ] : * ? / \&quot; and it must be less than 32 characters. In addition, you cannot use the same, case insensitive, $sheetname for more than one worksheet.</p>
<p>On systems with &quot;perl 5.8&quot; and later the &quot;add_worksheet()&quot; method will also handle strings in &quot;UTF-8&quot; format.</p>

<pre>    $worksheet = $workbook-&gt;add_worksheet(&quot;\x{263a}&quot;); # Smiley
</pre>
<p>On earlier Perl systems your can specify &quot;UTF-16BE&quot; worksheet names using an additional optional parameter:</p>

<pre>    my $name = pack 'n', 0x263a;
    $worksheet = $workbook-&gt;add_worksheet($name, 1);   # Smiley
</pre> <h3>add_format(%properties)</h3>
<p>The &quot;add_format()&quot; method can be used to create new Format objects which are used to apply formatting to a cell. You can either define the properties at creation time via a hash of property values or later via method calls.</p>

<pre>    $format1 = $workbook-&gt;add_format(%props); # Set properties at creation
    $format2 = $workbook-&gt;add_format();       # Set properties later
</pre>
<p>See the &quot;CELL FORMATTING&quot; section for more details about Format properties and how to set them.</p> <h3>add_chart(%properties)</h3>
<p>This method is use to create a new chart either as a standalone worksheet (the default) or as an embeddable object that can be inserted into a worksheet via the &quot;insert_chart()&quot; Worksheet method.</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'column' );
</pre>
<p>The properties that can be set are:</p>

<pre>    type     (required)
    name     (optional)
    embedded (optional)
</pre>
<ul> <li>&quot;type&quot; <p>This is a required parameter. It defines the type of chart that will be created.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line' );
    </pre> <p>The available types are:</p>  <pre>    area
    bar
    column
    line
    pie
    scatter
    stock
    </pre> </li> <li>&quot;name&quot; <p>Set the name for the chart sheet. The name property is optional and if it isn't supplied will default to &quot;Chart1 .. n&quot;. The name must be a valid Excel worksheet name. See &quot;add_worksheet()&quot; for more details on valid sheet names. The &quot;name&quot; property can be omitted for embedded charts.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', name =&gt; 'Results Chart' );
    </pre> </li> <li>&quot;embedded&quot; <p>Specifies that the Chart object will be inserted in a worksheet via the &quot;insert_chart()&quot; Worksheet method. It is an error to try insert a Chart that doesn't have this flag set.</p>  <pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure the chart.
    ...
    # Insert the chart into the a worksheet.
    $worksheet-&gt;insert_chart( 'E2', $chart );
    </pre> </li>
</ul>
<p>See Spreadsheet::WriteExcel::Chart for details on how to configure the chart object once it is created. See also the &quot;chart_*.pl&quot; programs in the examples directory of the distro.</p> <h3>add_chart_ext($chart_data, $chartname)</h3>
<p>This method is use to include externally generated charts in a Spreadsheet::WriteExcel file.</p>

<pre>    my $chart = $workbook-&gt;add_chart_ext('chart01.bin', 'Chart1');
</pre>
<p>This feature is semi-deprecated in favour of the &quot;native&quot; charts created using &quot;add_chart()&quot;. Read &quot;external_charts.txt&quot; (or &quot;.pod&quot;) in the external_charts directory of the distro for a full explanation.</p> <h3><b>close()</b></h3>
<p>In general your Excel file will be closed automatically when your program ends or when the Workbook object goes out of scope, however the &quot;close()&quot; method can be used to explicitly close an Excel file.</p>

<pre>    $workbook-&gt;close();
</pre>
<p>An explicit &quot;close()&quot; is required if the file must be closed prior to performing some external action on it such as copying it, reading its size or attaching it to an email.</p>
<p>In addition, &quot;close()&quot; may be required to prevent perl's garbage collector from disposing of the Workbook, Worksheet and Format objects in the wrong order. Situations where this can occur are:</p>
<ul> <li>If &quot;my()&quot; was not used to declare the scope of a workbook variable created using &quot;new()&quot;.</li> <li>If the &quot;new()&quot;, &quot;add_worksheet()&quot; or &quot;add_format()&quot; methods are called in subroutines.</li>
</ul>
<p>The reason for this is that Spreadsheet::WriteExcel relies on Perl's &quot;DESTROY&quot; mechanism to trigger destructor methods in a specific sequence. This may not happen in cases where the Workbook, Worksheet and Format variables are not lexically scoped or where they have different lexical scopes.</p>
<p>In general, if you create a file with a size of 0 bytes or you fail to create a file you need to call &quot;close()&quot;.</p>
<p>The return value of &quot;close()&quot; is the same as that returned by perl when it closes the file created by &quot;new()&quot;. This allows you to handle error conditions in the usual way:</p>

<pre>    $workbook-&gt;close() or die &quot;Error closing file: $!&quot;;
</pre> <h3><b>compatibility_mode()</b></h3>
<p>This method is used to improve compatibility with third party applications that read Excel files.</p>

<pre>    $workbook-&gt;compatibility_mode();
</pre>
<p>An Excel file is comprised of binary records that describe properties of a spreadsheet. Excel is reasonably liberal about this and, outside of a core subset, it doesn't require every possible record to be present when it reads a file. This is also true of Gnumeric and OpenOffice.Org Calc.</p>
<p>Spreadsheet::WriteExcel takes advantage of this fact to omit some records in order to minimise the amount of data stored in memory and to simplify and speed up the writing of files. However, some third party applications that read Excel files often expect certain records to be present. In &quot;compatibility mode&quot; Spreadsheet::WriteExcel writes these records and tries to be as close to an Excel generated file as possible.</p>
<p>Applications that require &quot;compatibility_mode()&quot; are Apache POI, Apple Numbers, and Quickoffice on Nokia, Palm and other devices. You should also use &quot;compatibility_mode()&quot; if your Excel file will be used as an external data source by another Excel file.</p>
<p>If you encounter other situations that require &quot;compatibility_mode()&quot;, please let me know.</p>
<p>It should be noted that &quot;compatibility_mode()&quot; requires additional data to be stored in memory and additional processing. This incurs a memory and speed penalty and may not be suitable for very large files (&gt;20MB).</p>
<p>You must call &quot;compatibility_mode()&quot; before calling &quot;add_worksheet()&quot;.</p> <h3><b>set_properties()</b></h3>
<p>The &quot;set_properties&quot; method can be used to set the document properties of the Excel file created by &quot;Spreadsheet::WriteExcel&quot;. These properties are visible when you use the &quot;File-&gt;Properties&quot; menu option in Excel and are also available to external applications that read or index windows files.</p>
<p>The properties should be passed as a hash of values as follows:</p>

<pre>    $workbook-&gt;set_properties(
        title    =&gt; 'This is an example spreadsheet',
        author   =&gt; 'John McNamara',
        comments =&gt; 'Created with Perl and Spreadsheet::WriteExcel',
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
</pre>
<p>User defined properties are not supported due to effort required.</p>
<p>In perl 5.8+ you can also pass UTF-8 strings as properties. See &quot;UNICODE IN EXCEL&quot;.</p>

<pre>    my $smiley = chr 0x263A;
    $workbook-&gt;set_properties(
        subject =&gt; &quot;Happy now? $smiley&quot;,
    );
</pre>
<p>With older versions of perl you can use a module to convert a non-ASCII string to a binary representation of UTF-8 and then pass an additional &quot;utf8&quot; flag to &quot;set_properties()&quot;:</p>

<pre>    my $smiley = pack 'H*', 'E298BA';
    $workbook-&gt;set_properties(
        subject =&gt; &quot;Happy now? $smiley&quot;,
        utf8    =&gt; 1,
    );
</pre>
<p>Usually Spreadsheet::WriteExcel allows you to use UTF-16 with pre 5.8 versions of perl. However, document properties don't support UTF-16 for these type of strings.</p>
<p>In order to promote the usefulness of Perl and the Spreadsheet::WriteExcel module consider adding a comment such as the following when using document properties:</p>

<pre>    $workbook-&gt;set_properties(
        ...,
        comments =&gt; 'Created with Perl and Spreadsheet::WriteExcel',
        ...,
    );
</pre>
<p>This feature requires that the &quot;OLE::Storage_Lite&quot; module is installed (which is usually the case for a standard Spreadsheet::WriteExcel installation). However, this also means that the resulting OLE document may <b>possibly</b> be buggy for files less than 7MB since it hasn't been as rigorously tested in that domain. As a result of this &quot;set_properties&quot; is currently incompatible with Gnumeric for files less than 7MB. This is being investigated. If you encounter any problems with this features let me know.</p>
<p>For convenience it is possible to pass either a hash or hash ref of arguments to this method.</p>
<p>See also the &quot;properties.pl&quot; program in the examples directory of the distro.</p> <h3><b>define_name()</b></h3>
<p>This method is used to defined a name that can be used to represent a value, a single cell or a range of cells in a workbook.</p>

<pre>    $workbook-&gt;define_name('Exchange_rate', '=0.96');
    $workbook-&gt;define_name('Sales',         '=Sheet1!$G$1:$H$10');
    $workbook-&gt;define_name('Sheet2!Sales',  '=Sheet2!$G$1:$G$10');
</pre>
<p>See the defined_name.pl program in the examples dir of the distro.</p>
<p>Note: This currently a beta feature. More documentation and examples will be added.</p> <h3><b>set_tempdir()</b></h3>
<p>For speed and efficiency &quot;Spreadsheet::WriteExcel&quot; stores worksheet data in temporary files prior to assembling the final workbook.</p>
<p>If Spreadsheet::WriteExcel is unable to create these temporary files it will store the required data in memory. This can be slow for large files.</p>
<p>The problem occurs mainly with IIS on Windows although it could feasibly occur on Unix systems as well. The problem generally occurs because the default temp file directory is defined as &quot;C:/&quot; or some other directory that IIS doesn't provide write access to.</p>
<p>To check if this might be a problem on a particular system you can run a simple test program with &quot;-w&quot; or &quot;use warnings&quot;. This will generate a warning if the module cannot create the required temporary files:</p>

<pre>    #!/usr/bin/perl -w
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('test.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
</pre>
<p>To avoid this problem the &quot;set_tempdir()&quot; method can be used to specify a directory that is accessible for the creation of temporary files.</p>
<p>The &quot;File::Temp&quot; module is used to create the temporary files. File::Temp uses &quot;File::Spec&quot; to determine an appropriate location for these files such as &quot;/tmp&quot; or &quot;c:\windows\temp&quot;. You can find out which directory is used on your system as follows:</p>

<pre>    perl -MFile::Spec -le &quot;print File::Spec-&gt;tmpdir&quot;
</pre>
<p>Even if the default temporary file directory is accessible you may wish to specify an alternative location for security or maintenance reasons:</p>

<pre>    $workbook-&gt;set_tempdir('/tmp/writeexcel');
    $workbook-&gt;set_tempdir('c:\windows\temp\writeexcel');
</pre>
<p>The directory for the temporary file must exist, &quot;set_tempdir()&quot; will not create a new directory.</p>
<p>One disadvantage of using the &quot;set_tempdir()&quot; method is that on some Windows systems it will limit you to approximately 800 concurrent tempfiles. This means that a single program running on one of these systems will be limited to creating a total of 800 workbook and worksheet objects. You can run multiple, non-concurrent programs to work around this if necessary.</p> <h3>set_custom_color($index, $red, $green, $blue)</h3>
<p>The &quot;set_custom_color()&quot; method can be used to override one of the built-in palette values with a more suitable colour.</p>
<p>The value for $index should be in the range 8..63, see &quot;COLOURS IN EXCEL&quot;.</p>
<p>The default named colours use the following indices:</p>

<pre>     8   =&gt;   black
     9   =&gt;   white
    10   =&gt;   red
    11   =&gt;   lime
    12   =&gt;   blue
    13   =&gt;   yellow
    14   =&gt;   magenta
    15   =&gt;   cyan
    16   =&gt;   brown
    17   =&gt;   green
    18   =&gt;   navy
    20   =&gt;   purple
    22   =&gt;   silver
    23   =&gt;   gray
    33   =&gt;   pink
    53   =&gt;   orange
</pre>
<p>A new colour is set using its RGB (red green blue) components. The $red, $green and $blue values must be in the range 0..255. You can determine the required values in Excel using the &quot;Tools-&gt;Options-&gt;Colors-&gt;Modify&quot; dialog.</p>
<p>The &quot;set_custom_color()&quot; workbook method can also be used with a HTML style &quot;#rrggbb&quot; hex value:</p>

<pre>    $workbook-&gt;set_custom_color(40, 255,  102,  0   ); # Orange
    $workbook-&gt;set_custom_color(40, 0xFF, 0x66, 0x00); # Same thing
    $workbook-&gt;set_custom_color(40, '#FF6600'       ); # Same thing
    my $font = $workbook-&gt;add_format(color =&gt; 40); # Use the modified colour
</pre>
<p>The return value from &quot;set_custom_color()&quot; is the index of the colour that was changed:</p>

<pre>    my $ferrari = $workbook-&gt;set_custom_color(40, 216, 12, 12);
    my $format  = $workbook-&gt;add_format(
                                        bg_color =&gt; $ferrari,
                                        pattern  =&gt; 1,
                                        border   =&gt; 1
                                      );
</pre> <h3>sheets(0, 1, ...)</h3>
<p>The &quot;sheets()&quot; method returns a list, or a sliced list, of the worksheets in a workbook.</p>
<p>If no arguments are passed the method returns a list of all the worksheets in the workbook. This is useful if you want to repeat an operation on each worksheet:</p>

<pre>    foreach $worksheet ($workbook-&gt;sheets()) {
       print $worksheet-&gt;get_name();
    }
</pre>
<p>You can also specify a slice list to return one or more worksheet objects:</p>

<pre>    $worksheet = $workbook-&gt;sheets(0);
    $worksheet-&gt;write('A1', 'Hello');
</pre>
<p>Or since return value from &quot;sheets()&quot; is a reference to a worksheet object you can write the above example as:</p>

<pre>    $workbook-&gt;sheets(0)-&gt;write('A1', 'Hello');
</pre>
<p>The following example returns the first and last worksheet in a workbook:</p>

<pre>    foreach $worksheet ($workbook-&gt;sheets(0, -1)) {
       # Do something
    }
</pre>
<p>Array slices are explained in the perldata manpage.</p> <h3><b>set_1904()</b></h3>
<p>Excel stores dates as real numbers where the integer part stores the number of days since the epoch and the fractional part stores the percentage of the day. The epoch can be either 1900 or 1904. Excel for Windows uses 1900 and Excel for Macintosh uses 1904. However, Excel on either platform will convert automatically between one system and the other.</p>
<p>Spreadsheet::WriteExcel stores dates in the 1900 format by default. If you wish to change this you can call the &quot;set_1904()&quot; workbook method. You can query the current value by calling the &quot;get_1904()&quot; workbook method. This returns 0 for 1900 and 1 for 1904.</p>
<p>See also &quot;DATES AND TIME IN EXCEL&quot; for more information about working with Excel's date system.</p>
<p>In general you probably won't need to use &quot;set_1904()&quot;.</p> <h3>set_codepage($codepage)</h3>
<p>The default code page or character set used by Spreadsheet::WriteExcel is ANSI. This is also the default used by Excel for Windows. Occasionally however it may be necessary to change the code page via the &quot;set_codepage()&quot; method.</p>
<p>Changing the code page may be required if your are using Spreadsheet::WriteExcel on the Macintosh and you are using characters outside the ASCII 128 character set:</p>

<pre>    $workbook-&gt;set_codepage(1); # ANSI, MS Windows
    $workbook-&gt;set_codepage(2); # Apple Macintosh
</pre>
<p>The &quot;set_codepage()&quot; method is rarely required.</p> <h2>WORKSHEET METHODS</h2>
<p>A new worksheet is created by calling the &quot;add_worksheet()&quot; method from a workbook object:</p>

<pre>    $worksheet1 = $workbook-&gt;add_worksheet();
    $worksheet2 = $workbook-&gt;add_worksheet();
</pre>
<p>The following methods are available through a new worksheet:</p>

<pre>    write()
    write_number()
    write_string()
    write_utf16be_string()
    write_utf16le_string()
    keep_leading_zeros()
    write_blank()
    write_row()
    write_col()
    write_date_time()
    write_url()
    write_url_range()
    write_formula()
    store_formula()
    repeat_formula()
    write_comment()
    show_comments()
    add_write_handler()
    insert_image()
    insert_chart()
    data_validation()
    get_name()
    activate()
    select()
    hide()
    set_first_sheet()
    protect()
    set_selection()
    set_row()
    set_column()
    outline_settings()
    freeze_panes()
    split_panes()
    merge_range()
    set_zoom()
    right_to_left()
    hide_zero()
    set_tab_color()
    autofilter()
</pre> <h3>Cell notation</h3>
<p>Spreadsheet::WriteExcel supports two forms of notation to designate the position of cells: Row-column notation and A1 notation.</p>
<p>Row-column notation uses a zero based index for both row and column while A1 notation uses the standard Excel alphanumeric sequence of column letter and 1-based row. For example:</p>

<pre>    (0, 0)      # The top left cell in row-column notation.
    ('A1')      # The top left cell in A1 notation.
    (1999, 29)  # Row-column notation.
    ('AD2000')  # The same cell in A1 notation.
</pre>
<p>Row-column notation is useful if you are referring to cells programmatically:</p>

<pre>    for my $i (0 .. 9) {
        $worksheet-&gt;write($i, 0, 'Hello'); # Cells A1 to A10
    }
</pre>
<p>A1 notation is useful for setting up a worksheet manually and for working with formulas:</p>

<pre>    $worksheet-&gt;write('H1', 200);
    $worksheet-&gt;write('H2', '=H1+1');
</pre>
<p>In formulas and applicable methods you can also use the &quot;A:A&quot; column notation:</p>

<pre>    $worksheet-&gt;write('A1', '=SUM(B:B)');
</pre>
<p>The &quot;Spreadsheet::WriteExcel::Utility&quot; module that is included in the distro contains helper functions for dealing with A1 notation, for example:</p>

<pre>    use Spreadsheet::WriteExcel::Utility;
    ($row, $col)    = xl_cell_to_rowcol('C2');  # (1, 2)
    $str            = xl_rowcol_to_cell(1, 2);  # C2
</pre>
<p>For simplicity, the parameter lists for the worksheet method calls in the following sections are given in terms of row-column notation. In all cases it is also possible to use A1 notation.</p>
<p>Note: in Excel it is also possible to use a R1C1 notation. This is not supported by Spreadsheet::WriteExcel.</p> <h3>write($row, $column, $token, $format)</h3>
<p>Excel makes a distinction between data types such as strings, numbers, blanks, formulas and hyperlinks. To simplify the process of writing data the &quot;write()&quot; method acts as a general alias for several more specific methods:</p>

<pre>    write_string()
    write_number()
    write_blank()
    write_formula()
    write_url()
    write_row()
    write_col()
</pre>
<p>The general rule is that if the data looks like a <i>something</i> then a <i>something</i> is written. Here are some examples in both row-column and A1 notation:</p>

<pre>                                                      # Same as:
    $worksheet-&gt;write(0, 0, 'Hello'                ); # write_string()
    $worksheet-&gt;write(1, 0, 'One'                  ); # write_string()
    $worksheet-&gt;write(2, 0,  2                     ); # write_number()
    $worksheet-&gt;write(3, 0,  3.00001               ); # write_number()
    $worksheet-&gt;write(4, 0,  &quot;&quot;                    ); # write_blank()
    $worksheet-&gt;write(5, 0,  ''                    ); # write_blank()
    $worksheet-&gt;write(6, 0,  undef                 ); # write_blank()
    $worksheet-&gt;write(7, 0                         ); # write_blank()
    $worksheet-&gt;write(8, 0,  'http://www.perl.com/'); # write_url()
    $worksheet-&gt;write('A9',  'ftp://ftp.cpan.org/' ); # write_url()
    $worksheet-&gt;write('A10', 'internal:Sheet1!A1'  ); # write_url()
    $worksheet-&gt;write('A11', 'external:c:\foo.xls' ); # write_url()
    $worksheet-&gt;write('A12', '=A3 + 3*A4'          ); # write_formula()
    $worksheet-&gt;write('A13', '=SIN(PI()/4)'        ); # write_formula()
    $worksheet-&gt;write('A14', \@array               ); # write_row()
    $worksheet-&gt;write('A15', [\@array]             ); # write_col()
    # And if the keep_leading_zeros property is set:
    $worksheet-&gt;write('A16', '2'                   ); # write_number()
    $worksheet-&gt;write('A17', '02'                  ); # write_string()
    $worksheet-&gt;write('A18', '00002'               ); # write_string()
</pre>
<p>The &quot;looks like&quot; rule is defined by regular expressions:</p>
<p>&quot;write_number()&quot; if $token is a number based on the following regex: &quot;$token =~ /^([+-]?)(?=\d|\.\d)\d*(\.\d*)?([Ee]([+-]?\d+))?$/&quot;.</p>
<p>&quot;write_string()&quot; if &quot;keep_leading_zeros()&quot; is set and $token is an integer with leading zeros based on the following regex: &quot;$token =~ /^0\d+$/&quot;.</p>
<p>&quot;write_blank()&quot; if $token is undef or a blank string: &quot;undef&quot;, &quot;&quot; or ''.</p>
<p>&quot;write_url()&quot; if $token is a http, https, ftp or mailto URL based on the following regexes: &quot;$token =~ m|^[fh]tt?ps?://|&quot; or &quot;$token =~ m|^mailto:|&quot;.</p>
<p>&quot;write_url()&quot; if $token is an internal or external sheet reference based on the following regex: &quot;$token =~ m[^(in|ex)ternal:]&quot;.</p>
<p>&quot;write_formula()&quot; if the first character of $token is &quot;=&quot;.</p>
<p>&quot;write_row()&quot; if $token is an array ref.</p>
<p>&quot;write_col()&quot; if $token is an array ref of array refs.</p>
<p>&quot;write_string()&quot; if none of the previous conditions apply.</p>
<p>The $format parameter is optional. It should be a valid Format object, see &quot;CELL FORMATTING&quot;:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color('red');
    $format-&gt;set_align('center');
    $worksheet-&gt;write(4, 0, 'Hello', $format); # Formatted string
</pre>
<p>The <b>write()</b> method will ignore empty strings or &quot;undef&quot; tokens unless a format is also supplied. As such you needn't worry about special handling for empty or &quot;undef&quot; values in your data. See also the &quot;write_blank()&quot; method.</p>
<p>One problem with the &quot;write()&quot; method is that occasionally data looks like a number but you don't want it treated as a number. For example, zip codes or ID numbers often start with a leading zero. If you write this data as a number then the leading zero(s) will be stripped. You can change this default behaviour by using the &quot;keep_leading_zeros()&quot; method. While this property is in place any integers with leading zeros will be treated as strings and the zeros will be preserved. See the &quot;keep_leading_zeros()&quot; section for a full discussion of this issue.</p>
<p>You can also add your own data handlers to the &quot;write()&quot; method using &quot;add_write_handler()&quot;.</p>
<p>On systems with &quot;perl 5.8&quot; and later the &quot;write()&quot; method will also handle Unicode strings in &quot;UTF-8&quot; format.</p>
<p>The &quot;write&quot; methods return:</p>

<pre>    0 for success.
   -1 for insufficient number of arguments.
   -2 for row or column out of bounds.
   -3 for string too long.
</pre> <h3>write_number($row, $column, $number, $format)</h3>
<p>Write an integer or a float to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_number(0, 0,  123456);
    $worksheet-&gt;write_number('A2',  2.3451);
</pre>
<p>See the note about &quot;Cell notation&quot;. The $format parameter is optional.</p>
<p>In general it is sufficient to use the &quot;write()&quot; method.</p> <h3>write_string($row, $column, $string, $format)</h3>
<p>Write a string to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_string(0, 0, 'Your text here' );
    $worksheet-&gt;write_string('A2', 'or here' );
</pre>
<p>The maximum string size is 32767 characters. However the maximum string segment that Excel can display in a cell is 1000. All 32767 characters can be displayed in the formula bar.</p>
<p>The $format parameter is optional.</p>
<p>On systems with &quot;perl 5.8&quot; and later the &quot;write()&quot; method will also handle strings in &quot;UTF-8&quot; format. With older perls you can also write Unicode in &quot;UTF16&quot; format via the &quot;write_utf16be_string()&quot; method. See also the &quot;unicode_*.pl&quot; programs in the examples directory of the distro.</p>
<p>In general it is sufficient to use the &quot;write()&quot; method. However, you may sometimes wish to use the &quot;write_string()&quot; method to write data that looks like a number but that you don't want treated as a number. For example, zip codes or phone numbers:</p>

<pre>    # Write as a plain string
    $worksheet-&gt;write_string('A1', '01209');
</pre>
<p>However, if the user edits this string Excel may convert it back to a number. To get around this you can use the Excel text format &quot;@&quot;:</p>

<pre>    # Format as a string. Doesn't change to a number when edited
    my $format1 = $workbook-&gt;add_format(num_format =&gt; '@');
    $worksheet-&gt;write_string('A2', '01209', $format1);
</pre>
<p>See also the note about &quot;Cell notation&quot;.</p> <h3>write_utf16be_string($row, $column, $string, $format)</h3>
<p>This method is used to write &quot;UTF-16BE&quot; strings to a cell in Excel. It is functionally the same as the &quot;write_string()&quot; method except that the string should be in &quot;UTF-16BE&quot; Unicode format. It is generally easier, when using Spreadsheet::WriteExcel, to write unicode strings in &quot;UTF-8&quot; format, see &quot;UNICODE IN EXCEL&quot;. The &quot;write_utf16be_string()&quot; method is mainly of use in versions of perl prior to 5.8.</p>
<p>The following is a simple example showing how to write some Unicode strings in &quot;UTF-16BE&quot; format:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    use Unicode::Map();
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('utf_16_be.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    # Increase the column width for clarity
    $worksheet-&gt;set_column('A:A', 25);
    # Write a Unicode character
    #
    my $smiley = pack 'n', 0x263a;
    # Increase the font size for legibility.
    my $big_font = $workbook-&gt;add_format(size =&gt; 72);
    $worksheet-&gt;write_utf16be_string('A3', $smiley, $big_font);
    # Write a phrase in Cyrillic using a hex-encoded string
    #
    my $str = pack 'H*', '042d0442043e0020044404400430043704300020043d' .
                         '043000200440044304410441043a043e043c0021';
    $worksheet-&gt;write_utf16be_string('A5', $str);
    # Map a string to UTF-16BE using an external module.
    #
    my $map   = Unicode::Map-&gt;new('ISO-8859-1');
    my $utf16 = $map-&gt;to_unicode('Hello world!');
    $worksheet-&gt;write_utf16be_string('A7', $utf16);
</pre>
<p>You can convert ASCII encodings to the required &quot;UTF-16BE&quot; format using one of the many Unicode modules on CPAN. For example &quot;Unicode::Map&quot; and &quot;Unicode::String&quot;: &lt;http://search.cpan.org/author/MSCHWARTZ/Unicode-Map/Map.pm&gt; and &lt;http://search.cpan.org/author/GAAS/Unicode-String/String.pm&gt;.</p>
<p>For a full list of the Perl Unicode modules see: &lt;http://search.cpan.org/search?query=unicode&amp;mode=all&gt;.</p>
<p>&quot;UTF-16BE&quot; is the format most often returned by &quot;Perl&quot; modules that generate &quot;UTF-16&quot;. To write &quot;UTF-16&quot; strings in little-endian format use the &quot;write_utf16be_string_le()&quot; method below.</p>
<p>The &quot;write_utf16be_string()&quot; method was previously called &quot;write_unicode()&quot;. That, overly general, name is still supported but deprecated.</p>
<p>See also the &quot;unicode_*.pl&quot; programs in the examples directory of the distro.</p> <h3>write_utf16le_string($row, $column, $string, $format)</h3>
<p>This method is the same as &quot;write_utf16be()&quot; except that the string should be 16-bit characters in little-endian format. This is generally referred to as &quot;UTF-16LE&quot;. See &quot;UNICODE IN EXCEL&quot;.</p>
<p>&quot;UTF-16&quot; data can be changed from little-endian to big-endian format (and vice-versa) as follows:</p>

<pre>    $utf16be = pack 'n*', unpack 'v*', $utf16le;
</pre> <h3><b>keep_leading_zeros()</b></h3>
<p>This method changes the default handling of integers with leading zeros when using the &quot;write()&quot; method.</p>
<p>The &quot;write()&quot; method uses regular expressions to determine what type of data to write to an Excel worksheet. If the data looks like a number it writes a number using &quot;write_number()&quot;. One problem with this approach is that occasionally data looks like a number but you don't want it treated as a number.</p>
<p>Zip codes and ID numbers, for example, often start with a leading zero. If you write this data as a number then the leading zero(s) will be stripped. This is the also the default behaviour when you enter data manually in Excel.</p>
<p>To get around this you can use one of three options. Write a formatted number, write the number as a string or use the &quot;keep_leading_zeros()&quot; method to change the default behaviour of &quot;write()&quot;:</p>

<pre>    # Implicitly write a number, the leading zero is removed: 1209
    $worksheet-&gt;write('A1', '01209');
    # Write a zero padded number using a format: 01209
    my $format1 = $workbook-&gt;add_format(num_format =&gt; '00000');
    $worksheet-&gt;write('A2', '01209', $format1);
    # Write explicitly as a string: 01209
    $worksheet-&gt;write_string('A3', '01209');
    # Write implicitly as a string: 01209
    $worksheet-&gt;keep_leading_zeros();
    $worksheet-&gt;write('A4', '01209');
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
    my $format2 = $workbook-&gt;add_format(num_format =&gt; '@');
    $worksheet-&gt;write_string('A5', '01209', $format2);
</pre>
<p>The &quot;keep_leading_zeros()&quot; property is off by default. The &quot;keep_leading_zeros()&quot; method takes 0 or 1 as an argument. It defaults to 1 if an argument isn't specified:</p>

<pre>    $worksheet-&gt;keep_leading_zeros();  # Set on
    $worksheet-&gt;keep_leading_zeros(1); # Set on
    $worksheet-&gt;keep_leading_zeros(0); # Set off
</pre>
<p>See also the &quot;add_write_handler()&quot; method.</p> <h3>write_blank($row, $column, $format)</h3>
<p>Write a blank cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_blank(0, 0, $format);
</pre>
<p>This method is used to add formatting to a cell which doesn't contain a string or number value.</p>
<p>Excel differentiates between an &quot;Empty&quot; cell and a &quot;Blank&quot; cell. An &quot;Empty&quot; cell is a cell which doesn't contain data whilst a &quot;Blank&quot; cell is a cell which doesn't contain data but does contain formatting. Excel stores &quot;Blank&quot; cells but ignores &quot;Empty&quot; cells.</p>
<p>As such, if you write an empty cell without formatting it is ignored:</p>

<pre>    $worksheet-&gt;write('A1',  undef, $format); # write_blank()
    $worksheet-&gt;write('A2',  undef         ); # Ignored
</pre>
<p>This seemingly uninteresting fact means that you can write arrays of data without special treatment for undef or empty string values.</p>
<p>See the note about &quot;Cell notation&quot;.</p> <h3>write_row($row, $column, $array_ref, $format)</h3>
<p>The &quot;write_row()&quot; method can be used to write a 1D or 2D array of data in one go. This is useful for converting the results of a database query into an Excel worksheet. You must pass a reference to the array of data rather than the array itself. The &quot;write()&quot; method is then called for each element of the data. For example:</p>

<pre>    @array      = ('awk', 'gawk', 'mawk');
    $array_ref  = \@array;
    $worksheet-&gt;write_row(0, 0, $array_ref);
    # The above example is equivalent to:
    $worksheet-&gt;write(0, 0, $array[0]);
    $worksheet-&gt;write(0, 1, $array[1]);
    $worksheet-&gt;write(0, 2, $array[2]);
</pre>
<p>Note: For convenience the &quot;write()&quot; method behaves in the same way as &quot;write_row()&quot; if it is passed an array reference. Therefore the following two method calls are equivalent:</p>

<pre>    $worksheet-&gt;write_row('A1', $array_ref); # Write a row of data
    $worksheet-&gt;write(    'A1', $array_ref); # Same thing
</pre>
<p>As with all of the write methods the $format parameter is optional. If a format is specified it is applied to all the elements of the data array.</p>
<p>Array references within the data will be treated as columns. This allows you to write 2D arrays of data in one go. For example:</p>

<pre>    @eec =  (
                ['maggie', 'milly', 'molly', 'may'  ],
                [13,       14,      15,      16     ],
                ['shell',  'star',  'crab',  'stone']
            );
    $worksheet-&gt;write_row('A1', \@eec);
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
<p>To write the data in a row-column order refer to the &quot;write_col()&quot; method below.</p>
<p>Any &quot;undef&quot; values in the data will be ignored unless a format is applied to the data, in which case a formatted blank cell will be written. In either case the appropriate row or column value will still be incremented.</p>
<p>To find out more about array references refer to &quot;perlref&quot; and &quot;perlreftut&quot; in the main Perl documentation. To find out more about 2D arrays or &quot;lists of lists&quot; refer to &quot;perllol&quot;.</p>
<p>The &quot;write_row()&quot; method returns the first error encountered when writing the elements of the data or zero if no errors were encountered. See the return values described for the &quot;write()&quot; method above.</p>
<p>See also the &quot;write_arrays.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>The &quot;write_row()&quot; method allows the following idiomatic conversion of a text file to an Excel file:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('file.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    open INPUT, 'file.txt' or die &quot;Couldn't open file: $!&quot;;
    $worksheet-&gt;write($.-1, 0, [split]) while &lt;INPUT&gt;;
</pre> <h3>write_col($row, $column, $array_ref, $format)</h3>
<p>The &quot;write_col()&quot; method can be used to write a 1D or 2D array of data in one go. This is useful for converting the results of a database query into an Excel worksheet. You must pass a reference to the array of data rather than the array itself. The &quot;write()&quot; method is then called for each element of the data. For example:</p>

<pre>    @array      = ('awk', 'gawk', 'mawk');
    $array_ref  = \@array;
    $worksheet-&gt;write_col(0, 0, $array_ref);
    # The above example is equivalent to:
    $worksheet-&gt;write(0, 0, $array[0]);
    $worksheet-&gt;write(1, 0, $array[1]);
    $worksheet-&gt;write(2, 0, $array[2]);
</pre>
<p>As with all of the write methods the $format parameter is optional. If a format is specified it is applied to all the elements of the data array.</p>
<p>Array references within the data will be treated as rows. This allows you to write 2D arrays of data in one go. For example:</p>

<pre>    @eec =  (
                ['maggie', 'milly', 'molly', 'may'  ],
                [13,       14,      15,      16     ],
                ['shell',  'star',  'crab',  'stone']
            );
    $worksheet-&gt;write_col('A1', \@eec);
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
<p>To write the data in a column-row order refer to the &quot;write_row()&quot; method above.</p>
<p>Any &quot;undef&quot; values in the data will be ignored unless a format is applied to the data, in which case a formatted blank cell will be written. In either case the appropriate row or column value will still be incremented.</p>
<p>As noted above the &quot;write()&quot; method can be used as a synonym for &quot;write_row()&quot; and &quot;write_row()&quot; handles nested array refs as columns. Therefore, the following two method calls are equivalent although the more explicit call to &quot;write_col()&quot; would be preferable for maintainability:</p>

<pre>    $worksheet-&gt;write_col('A1', $array_ref    ); # Write a column of data
    $worksheet-&gt;write(    'A1', [ $array_ref ]); # Same thing
</pre>
<p>To find out more about array references refer to &quot;perlref&quot; and &quot;perlreftut&quot; in the main Perl documentation. To find out more about 2D arrays or &quot;lists of lists&quot; refer to &quot;perllol&quot;.</p>
<p>The &quot;write_col()&quot; method returns the first error encountered when writing the elements of the data or zero if no errors were encountered. See the return values described for the &quot;write()&quot; method above.</p>
<p>See also the &quot;write_arrays.pl&quot; program in the &quot;examples&quot; directory of the distro.</p> <h3>write_date_time($row, $col, $date_string, $format)</h3>
<p>The &quot;write_date_time()&quot; method can be used to write a date or time to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_date_time('A1', '2004-05-13T23:20', $date_format);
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

<pre>    my $date_format = $workbook-&gt;add_format(num_format =&gt; 'mm/dd/yy');
    $worksheet-&gt;write_date_time('A1', '2004-05-13T23:20', $date_format);
</pre>
<p>Valid dates should be in the range 1900-01-01 to 9999-12-31, for the 1900 epoch and 1904-01-01 to 9999-12-31, for the 1904 epoch. As with Excel, dates outside these ranges will be written as a string.</p>
<p>See also the date_time.pl program in the &quot;examples&quot; directory of the distro.</p> <h3>write_url($row, $col, $url, $label, $format)</h3>
<p>Write a hyperlink to a URL in the cell specified by $row and $column. The hyperlink is comprised of two elements: the visible label and the invisible link. The visible label is the same as the link unless an alternative label is specified. The parameters $label and the $format are optional and their position is interchangeable.</p>
<p>The label is written using the &quot;write()&quot; method. Therefore it is possible to write strings, numbers or formulas as labels.</p>
<p>There are four web style URI's supported: &quot;http://&quot;, &quot;https://&quot;, &quot;ftp://&quot; and &quot;mailto:&quot;:</p>

<pre>    $worksheet-&gt;write_url(0, 0,  'ftp://www.perl.org/'                  );
    $worksheet-&gt;write_url(1, 0,  'http://www.perl.com/', 'Perl home'    );
    $worksheet-&gt;write_url('A3',  'http://www.perl.com/', $format        );
    $worksheet-&gt;write_url('A4',  'http://www.perl.com/', 'Perl', $format);
    $worksheet-&gt;write_url('A5',  'mailto:jmcnamara@cpan.org'            );
</pre>
<p>There are two local URIs supported: &quot;internal:&quot; and &quot;external:&quot;. These are used for hyperlinks to internal worksheet references or external workbook and worksheet references:</p>

<pre>    $worksheet-&gt;write_url('A6',  'internal:Sheet2!A1'                   );
    $worksheet-&gt;write_url('A7',  'internal:Sheet2!A1',   $format        );
    $worksheet-&gt;write_url('A8',  'internal:Sheet2!A1:B2'                );
    $worksheet-&gt;write_url('A9',  q{internal:'Sales Data'!A1}            );
    $worksheet-&gt;write_url('A10', 'external:c:\temp\foo.xls'             );
    $worksheet-&gt;write_url('A11', 'external:c:\temp\foo.xls#Sheet2!A1'   );
    $worksheet-&gt;write_url('A12', 'external:..\..\..\foo.xls'            );
    $worksheet-&gt;write_url('A13', 'external:..\..\..\foo.xls#Sheet2!A1'  );
    $worksheet-&gt;write_url('A13', 'external:\\\\NETWORK\share\foo.xls'   );
</pre>
<p>All of the these URI types are recognised by the &quot;write()&quot; method, see above.</p>
<p>Worksheet references are typically of the form &quot;Sheet1!A1&quot;. You can also refer to a worksheet range using the standard Excel notation: &quot;Sheet1!A1:B2&quot;.</p>
<p>In external links the workbook and worksheet name must be separated by the &quot;#&quot; character: &quot;external:Workbook.xls#Sheet1!A1'&quot;.</p>
<p>You can also link to a named range in the target worksheet. For example say you have a named range called &quot;my_name&quot; in the workbook &quot;c:\temp\foo.xls&quot; you could link to it as follows:</p>

<pre>    $worksheet-&gt;write_url('A14', 'external:c:\temp\foo.xls#my_name');
</pre>
<p>Note, you cannot currently create named ranges with &quot;Spreadsheet::WriteExcel&quot;.</p>
<p>Excel requires that worksheet names containing spaces or non alphanumeric characters are single quoted as follows &quot;'Sales Data'!A1&quot;. If you need to do this in a single quoted string then you can either escape the single quotes &quot;\'&quot; or use the quote operator &quot;q{}&quot; as described in &quot;perlop&quot; in the main Perl documentation.</p>
<p>Links to network files are also supported. MS/Novell Network files normally begin with two back slashes as follows &quot;\\NETWORK\etc&quot;. In order to generate this in a single or double quoted string you will have to escape the backslashes, '\\\\NETWORK\etc'.</p>
<p>If you are using double quote strings then you should be careful to escape anything that looks like a metacharacter. For more information see &quot;perlfaq5: Why can't I use &quot;C:\temp\foo&quot; in DOS paths?&quot;.</p>
<p>Finally, you can avoid most of these quoting problems by using forward slashes. These are translated internally to backslashes:</p>

<pre>    $worksheet-&gt;write_url('A14', &quot;external:c:/temp/foo.xls&quot;             );
    $worksheet-&gt;write_url('A15', 'external://NETWORK/share/foo.xls'     );
</pre>
<p>See also, the note about &quot;Cell notation&quot;.</p> <h3>write_url_range($row1, $col1, $row2, $col2, $url, $string, $format)</h3>
<p>This method is essentially the same as the &quot;write_url()&quot; method described above. The main difference is that you can specify a link for a range of cells:</p>

<pre>    $worksheet-&gt;write_url(0, 0, 0, 3, 'ftp://www.perl.org/'              );
    $worksheet-&gt;write_url(1, 0, 0, 3, 'http://www.perl.com/', 'Perl home');
    $worksheet-&gt;write_url('A3:D3',    'internal:Sheet2!A1'               );
    $worksheet-&gt;write_url('A4:D4',    'external:c:\temp\foo.xls'         );
</pre>
<p>This method is generally only required when used in conjunction with merged cells. See the &quot;merge_range()&quot; method and the &quot;merge&quot; property of a Format object, &quot;CELL FORMATTING&quot;.</p>
<p>There is no way to force this behaviour through the &quot;write()&quot; method.</p>
<p>The parameters $string and the $format are optional and their position is interchangeable. However, they are applied only to the first cell in the range.</p>
<p>See also, the note about &quot;Cell notation&quot;.</p> <h3>write_formula($row, $column, $formula, $format, $value)</h3>
<p>Write a formula or function to the cell specified by $row and $column:</p>

<pre>    $worksheet-&gt;write_formula(0, 0, '=$B$3 + B4'  );
    $worksheet-&gt;write_formula(1, 0, '=SIN(PI()/4)');
    $worksheet-&gt;write_formula(2, 0, '=SUM(B1:B5)' );
    $worksheet-&gt;write_formula('A4', '=IF(A3&gt;1,&quot;Yes&quot;, &quot;No&quot;)'   );
    $worksheet-&gt;write_formula('A5', '=AVERAGE(1, 2, 3, 4)'    );
    $worksheet-&gt;write_formula('A6', '=DATEVALUE(&quot;1-Jan-2001&quot;)');
</pre>
<p>See the note about &quot;Cell notation&quot;. For more information about writing Excel formulas see &quot;FORMULAS AND FUNCTIONS IN EXCEL&quot;</p>
<p>See also the section &quot;Improving performance when working with formulas&quot; and the &quot;store_formula()&quot; and &quot;repeat_formula()&quot; methods.</p>
<p>If required, it is also possible to specify the calculated value of the formula. This is occasionally necessary when working with non-Excel applications that don't calculate the value of the formula. The calculated $value is added at the end of the argument list:</p>

<pre>    $worksheet-&gt;write('A1', '=2+2', $format, 4);
</pre>
<p>However, this probably isn't something that will ever need to do. If you do use this feature then do so with care.</p> <h3>store_formula($formula)</h3>
<p>The &quot;store_formula()&quot; method is used in conjunction with &quot;repeat_formula()&quot; to speed up the generation of repeated formulas. See &quot;Improving performance when working with formulas&quot; in &quot;FORMULAS AND FUNCTIONS IN EXCEL&quot;.</p>
<p>The &quot;store_formula()&quot; method pre-parses a textual representation of a formula and stores it for use at a later stage by the &quot;repeat_formula()&quot; method.</p>
<p>&quot;store_formula()&quot; carries the same speed penalty as &quot;write_formula()&quot;. However, in practice it will be used less frequently.</p>
<p>The return value of this method is a scalar that can be thought of as a reference to a formula.</p>

<pre>    my $sin = $worksheet-&gt;store_formula('=SIN(A1)');
    my $cos = $worksheet-&gt;store_formula('=COS(A1)');
    $worksheet-&gt;repeat_formula('B1', $sin, $format, 'A1', 'A2');
    $worksheet-&gt;repeat_formula('C1', $cos, $format, 'A1', 'A2');
</pre>
<p>Although &quot;store_formula()&quot; is a worksheet method the return value can be used in any worksheet:</p>

<pre>    my $now = $worksheet-&gt;store_formula('=NOW()');
    $worksheet1-&gt;repeat_formula('B1', $now);
    $worksheet2-&gt;repeat_formula('B1', $now);
    $worksheet3-&gt;repeat_formula('B1', $now);
</pre> <h3>repeat_formula($row, $col, $formula, $format, ($pattern =&gt; $replace, ...))</h3>
<p>The &quot;repeat_formula()&quot; method is used in conjunction with &quot;store_formula()&quot; to speed up the generation of repeated formulas. See &quot;Improving performance when working with formulas&quot; in &quot;FORMULAS AND FUNCTIONS IN EXCEL&quot;.</p>
<p>In many respects &quot;repeat_formula()&quot; behaves like &quot;write_formula()&quot; except that it is significantly faster.</p>
<p>The &quot;repeat_formula()&quot; method creates a new formula based on the pre-parsed tokens returned by &quot;store_formula()&quot;. The new formula is generated by substituting $pattern, $replace pairs in the stored formula:</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=A1 * 3 + 50');
    for my $row (0..99) {
        $worksheet-&gt;repeat_formula($row, 1, $formula, $format, 'A1', 'A'.($row +1));
    }
</pre>
<p>It should be noted that &quot;repeat_formula()&quot; doesn't modify the tokens. In the above example the substitution is always made against the original token, &quot;A1&quot;, which doesn't change.</p>
<p>As usual, you can use &quot;undef&quot; if you don't wish to specify a $format:</p>

<pre>    $worksheet-&gt;repeat_formula('B2', $formula, $format, 'A1', 'A2');
    $worksheet-&gt;repeat_formula('B3', $formula, undef,   'A1', 'A3');
</pre>
<p>The substitutions are made from left to right and you can use as many $pattern, $replace pairs as you need. However, each substitution is made only once:</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=A1 + A1');
    # Gives '=B1 + A1'
    $worksheet-&gt;repeat_formula('B1', $formula, undef, 'A1', 'B1');
    # Gives '=B1 + B1'
    $worksheet-&gt;repeat_formula('B2', $formula, undef, ('A1', 'B1') x 2);
</pre>
<p>Since the $pattern is interpolated each time that it is used it is worth using the &quot;qr&quot; operator to quote the pattern. The &quot;qr&quot; operator is explained in the &quot;perlop&quot; man page.</p>

<pre>    $worksheet-&gt;repeat_formula('B1', $formula, $format, qr/A1/, 'A2');
</pre>
<p>Care should be taken with the values that are substituted. The formula returned by &quot;repeat_formula()&quot; contains several other tokens in addition to those in the formula and these might also match the pattern that you are trying to replace. In particular you should avoid substituting a single 0, 1, 2 or 3.</p>
<p>You should also be careful to avoid false matches. For example the following snippet is meant to change the stored formula in steps from &quot;=A1 + SIN(A1)&quot; to &quot;=A10 + SIN(A10)&quot;.</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=A1 + SIN(A1)');
    for my $row (1 .. 10) {
        $worksheet-&gt;repeat_formula($row -1, 1, $formula, undef,
                                    qw/A1/, 'A' . $row,   #! Bad.
                                    qw/A1/, 'A' . $row    #! Bad.
                                  );
    }
</pre>
<p>However it contains a bug. In the last iteration of the loop when $row is 10 the following substitutions will occur:</p>

<pre>    s/A1/A10/;    changes    =A1 + SIN(A1)     to    =A10 + SIN(A1)
    s/A1/A10/;    changes    =A10 + SIN(A1)    to    =A100 + SIN(A1) # !!
</pre>
<p>The solution in this case is to use a more explicit match such as &quot;qw/^A1$/&quot;:</p>

<pre>        $worksheet-&gt;repeat_formula($row -1, 1, $formula, undef,
                                    qw/^A1$/, 'A' . $row,
                                    qw/^A1$/, 'A' . $row
                                  );
</pre>
<p>Another similar problem occurs due to the fact that substitutions are made in order. For example the following snippet is meant to change the stored formula from &quot;=A10 + A11&quot; to &quot;=A11 + A12&quot;:</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=A10 + A11');
    $worksheet-&gt;repeat_formula('A1', $formula, undef,
                                qw/A10/, 'A11',   #! Bad.
                                qw/A11/, 'A12'    #! Bad.
                              );
</pre>
<p>However, the actual substitution yields &quot;=A12 + A11&quot;:</p>

<pre>    s/A10/A11/;    changes    =A10 + A11    to    =A11 + A11
    s/A11/A12/;    changes    =A11 + A11    to    =A12 + A11 # !!
</pre>
<p>The solution here would be to reverse the order of the substitutions or to start with a stored formula that won't yield a false match such as &quot;=X10 + Y11&quot;:</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=X10 + Y11');
    $worksheet-&gt;repeat_formula('A1', $formula, undef,
                                qw/X10/, 'A11',
                                qw/Y11/, 'A12'
                              );
</pre>
<p>If you think that you have a problem related to a false match you can check the tokens that you are substituting against as follows.</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=A1*5+4');
    print &quot;@$formula\n&quot;;
</pre>
<p>See also the &quot;repeat.pl&quot; program in the &quot;examples&quot; directory of the distro.</p> <h3>write_comment($row, $column, $string, ...)</h3>
<p>The &quot;write_comment()&quot; method is used to add a comment to a cell. A cell comment is indicated in Excel by a small red triangle in the upper right-hand corner of the cell. Moving the cursor over the red triangle will reveal the comment.</p>
<p>The following example shows how to add a comment to a cell:</p>

<pre>    $worksheet-&gt;write        (2, 2, 'Hello');
    $worksheet-&gt;write_comment(2, 2, 'This is a comment.');
</pre>
<p>As usual you can replace the $row and $column parameters with an &quot;A1&quot; cell reference. See the note about &quot;Cell notation&quot;.</p>

<pre>    $worksheet-&gt;write        ('C3', 'Hello');
    $worksheet-&gt;write_comment('C3', 'This is a comment.');
</pre>
<p>On systems with &quot;perl 5.8&quot; and later the &quot;write_comment()&quot; method will also handle strings in &quot;UTF-8&quot; format.</p>

<pre>    $worksheet-&gt;write_comment('C3', &quot;\x{263a}&quot;);       # Smiley
    $worksheet-&gt;write_comment('C4', 'Comment ca va?');
</pre>
<p>In addition to the basic 3 argument form of &quot;write_comment()&quot; you can pass in several optional key/value pairs to control the format of the comment. For example:</p>

<pre>    $worksheet-&gt;write_comment('C3', 'Hello', visible =&gt; 1, author =&gt; 'Perl');
</pre>
<p>Most of these options are quite specific and in general the default comment behaviour will be all that you need. However, should you need greater control over the format of the cell comment the following options are available:</p>

<pre>    encoding
    author
    author_encoding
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
</pre>
<dl> 
<dt>Option: encoding</dt> 
<dd>This option is used to indicate that the comment string is encoded as &quot;UTF-16BE&quot;.  <pre>    my $comment = pack 'n', 0x263a; # UTF-16BE Smiley symbol
    $worksheet-&gt;write_comment('C3', $comment, encoding =&gt; 1);
    </pre> <p>If you wish to use Unicode characters in the comment string then the preferred method is to use perl 5.8 and &quot;UTF-8&quot; strings, see &quot;UNICODE IN EXCEL&quot;.</p> </dd> 
<dt>Option: author</dt> 
<dd>This option is used to indicate who the author of the comment is. Excel displays the author of the comment in the status bar at the bottom of the worksheet. This is usually of interest in corporate environments where several people might review and provide comments to a workbook.  <pre>    $worksheet-&gt;write_comment('C3', 'Atonement', author =&gt; 'Ian McEwan');
    </pre> </dd> 
<dt>Option: author_encoding</dt> 
<dd>This option is used to indicate that the author string is encoded as &quot;UTF-16BE&quot;.</dd> 
<dt>Option: visible</dt> 
<dd>This option is used to make a cell comment visible when the worksheet is opened. The default behaviour in Excel is that comments are initially hidden. However, it is also possible in Excel to make individual or all comments visible. In Spreadsheet::WriteExcel individual comments can be made visible as follows:  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', visible =&gt; 1);
    </pre> <p>It is possible to make all comments in a worksheet visible using the &quot;show_comments()&quot; worksheet method (see below). Alternatively, if all of the cell comments have been made visible you can hide individual comments:</p>  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', visible =&gt; 0);
    </pre> </dd> 
<dt>Option: x_scale</dt> 
<dd>This option is used to set the width of the cell comment box as a factor of the default width.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', x_scale =&gt; 2);
    $worksheet-&gt;write_comment('C4', 'Hello', x_scale =&gt; 4.2);
    </pre> </dd> 
<dt>Option: width</dt> 
<dd>This option is used to set the width of the cell comment box explicitly in pixels.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', width =&gt; 200);
    </pre> </dd> 
<dt>Option: y_scale</dt> 
<dd>This option is used to set the height of the cell comment box as a factor of the default height.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', y_scale =&gt; 2);
    $worksheet-&gt;write_comment('C4', 'Hello', y_scale =&gt; 4.2);
    </pre> </dd> 
<dt>Option: height</dt> 
<dd>This option is used to set the height of the cell comment box explicitly in pixels.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', height =&gt; 200);
    </pre> </dd> 
<dt>Option: color</dt> 
<dd>This option is used to set the background colour of cell comment box. You can use one of the named colours recognised by Spreadsheet::WriteExcel or a colour index. See &quot;COLOURS IN EXCEL&quot;.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', color =&gt; 'green');
    $worksheet-&gt;write_comment('C4', 'Hello', color =&gt; 0x35);    # Orange
    </pre> </dd> 
<dt>Option: start_cell</dt> 
<dd>This option is used to set the cell in which the comment will appear. By default Excel displays comments one cell to the right and one cell above the cell to which the comment relates. However, you can change this behaviour if you wish. In the following example the comment which would appear by default in cell &quot;D2&quot; is moved to &quot;E2&quot;.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', start_cell =&gt; 'E2');
    </pre> </dd> 
<dt>Option: start_row</dt> 
<dd>This option is used to set the row in which the comment will appear. See the &quot;start_cell&quot; option above. The row is zero indexed.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', start_row =&gt; 0);
    </pre> </dd> 
<dt>Option: start_col</dt> 
<dd>This option is used to set the column in which the comment will appear. See the &quot;start_cell&quot; option above. The column is zero indexed.  <pre>    $worksheet-&gt;write_comment('C3', 'Hello', start_col =&gt; 4);
    </pre> </dd> 
<dt>Option: x_offset</dt> 
<dd>This option is used to change the x offset, in pixels, of a comment within a cell:  <pre>    $worksheet-&gt;write_comment('C3', $comment, x_offset =&gt; 30);
    </pre> </dd> 
<dt>Option: y_offset</dt> 
<dd>This option is used to change the y offset, in pixels, of a comment within a cell:  <pre>    $worksheet-&gt;write_comment('C3', $comment, x_offset =&gt; 30);
    </pre> </dd>
</dl>
<p>You can apply as many of these options as you require.</p>
<p>See also &quot;ROW HEIGHTS AND WORKSHEET OBJECTS&quot;.</p> <h3><b>show_comments()</b></h3>
<p>This method is used to make all cell comments visible when a worksheet is opened.</p>
<p>Individual comments can be made visible using the &quot;visible&quot; parameter of the &quot;write_comment&quot; method (see above):</p>

<pre>    $worksheet-&gt;write_comment('C3', 'Hello', visible =&gt; 1);
</pre>
<p>If all of the cell comments have been made visible you can hide individual comments as follows:</p>

<pre>    $worksheet-&gt;write_comment('C3', 'Hello', visible =&gt; 0);
</pre> <h3>add_write_handler($re, $code_ref)</h3>
<p>This method is used to extend the Spreadsheet::WriteExcel <b>write()</b> method to handle user defined data.</p>
<p>If you refer to the section on &quot;write()&quot; above you will see that it acts as an alias for several more specific &quot;write_*&quot; methods. However, it doesn't always act in exactly the way that you would like it to.</p>
<p>One solution is to filter the input data yourself and call the appropriate &quot;write_*&quot; method. Another approach is to use the &quot;add_write_handler()&quot; method to add your own automated behaviour to &quot;write()&quot;.</p>
<p>The &quot;add_write_handler()&quot; method take two arguments, $re, a regular expression to match incoming data and $code_ref a callback function to handle the matched data:</p>

<pre>    $worksheet-&gt;add_write_handler(qr/^\d\d\d\d$/, \&amp;my_write);
</pre>
<p>(In the these examples the &quot;qr&quot; operator is used to quote the regular expression strings, see perlop for more details).</p>
<p>The method is used as follows. say you wished to write 7 digit ID numbers as a string so that any leading zeros were preserved*, you could do something like the following:</p>

<pre>    $worksheet-&gt;add_write_handler(qr/^\d{7}$/, \&amp;write_my_id);
    sub write_my_id {
        my $worksheet = shift;
        return $worksheet-&gt;write_string(@_);
    }
</pre>
<p>* You could also use the &quot;keep_leading_zeros()&quot; method for this.</p>
<p>Then if you call &quot;write()&quot; with an appropriate string it will be handled automatically:</p>

<pre>    # Writes 0000000. It would normally be written as a number; 0.
    $worksheet-&gt;write('A1', '0000000');
</pre>
<p>The callback function will receive a reference to the calling worksheet and all of the other arguments that were passed to &quot;write()&quot;. The callback will see an @_ argument list that looks like the following:</p>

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
<p>Your callback should &quot;return()&quot; the return value of the &quot;write_*&quot; method that was called or &quot;undef&quot; to indicate that you rejected the match and want &quot;write()&quot; to continue as normal.</p>
<p>So for example if you wished to apply the previous filter only to ID values that occur in the first column you could modify your callback function as follows:</p>

<pre>    sub write_my_id {
        my $worksheet = shift;
        my $col       = $_[1];
        if ($col == 0) {
            return $worksheet-&gt;write_string(@_);
        }
        else {
            # Reject the match and return control to write()
            return undef;
        }
    }
</pre>
<p>Now, you will get different behaviour for the first column and other columns:</p>

<pre>    $worksheet-&gt;write('A1', '0000000'); # Writes 0000000
    $worksheet-&gt;write('B1', '0000000'); # Writes 0
</pre>
<p>You may add more than one handler in which case they will be called in the order that they were added.</p>
<p>Note, the &quot;add_write_handler()&quot; method is particularly suited for handling dates.</p>
<p>See the &quot;write_handler 1-4&quot; programs in the &quot;examples&quot; directory for further examples.</p> <h3>insert_image($row, $col, $filename, $x, $y, $scale_x, $scale_y)</h3>
<p>This method can be used to insert a image into a worksheet. The image can be in PNG, JPEG or BMP format. The $x, $y, $scale_x and $scale_y parameters are optional.</p>

<pre>    $worksheet1-&gt;insert_image('A1', 'perl.bmp');
    $worksheet2-&gt;insert_image('A1', '../images/perl.bmp');
    $worksheet3-&gt;insert_image('A1', '.c:\images\perl.bmp');
</pre>
<p>The parameters $x and $y can be used to specify an offset from the top left hand corner of the cell specified by $row and $col. The offset values are in pixels.</p>

<pre>    $worksheet1-&gt;insert_image('A1', 'perl.bmp', 32, 10);
</pre>
<p>The default width of a cell is 63 pixels. The default height of a cell is 17 pixels. The pixels offsets can be calculated using the following relationships:</p>

<pre>    Wp = int(12We)   if We &lt;  1
    Wp = int(7We +5) if We &gt;= 1
    Hp = int(4/3He)
    where:
    We is the cell width in Excels units
    Wp is width in pixels
    He is the cell height in Excels units
    Hp is height in pixels
</pre>
<p>The offsets can be greater than the width or height of the underlying cell. This can be occasionally useful if you wish to align two or more images relative to the same cell.</p>
<p>The parameters $scale_x and $scale_y can be used to scale the inserted image horizontally and vertically:</p>

<pre>    # Scale the inserted image: width x 2.0, height x 0.8
    $worksheet-&gt;insert_image('A1', 'perl.bmp', 0, 0, 2, 0.8);
</pre>
<p>See also the &quot;images.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>BMP images must be 24 bit, true colour, bitmaps. In general it is best to avoid BMP images since they aren't compressed. The older &quot;insert_bitmap()&quot; method is still supported but deprecated.</p>
<p>See also &quot;ROW HEIGHTS AND WORKSHEET OBJECTS&quot;.</p> <h3>insert_chart($row, $col, $chart, $x, $y, $scale_x, $scale_y)</h3>
<p>This method can be used to insert a Chart object into a worksheet. The Chart must be created by the &quot;add_chart()&quot; Workbook method and it must have the &quot;embedded&quot; option set.</p>

<pre>    my $chart = $workbook-&gt;add_chart( type =&gt; 'line', embedded =&gt; 1 );
    # Configure the chart.
    ...
    # Insert the chart into the a worksheet.
    $worksheet-&gt;insert_chart('E2', $chart);
</pre>
<p>See &quot;add_chart()&quot; for details on how to create the Chart object and Spreadsheet::WriteExcel::Chart for details on how to configure it. See also the &quot;chart_*.pl&quot; programs in the examples directory of the distro.</p>
<p>The $x, $y, $scale_x and $scale_y parameters are optional.</p>
<p>The parameters $x and $y can be used to specify an offset from the top left hand corner of the cell specified by $row and $col. The offset values are in pixels. See the &quot;insert_image&quot; method above for more information on sizes.</p>

<pre>    $worksheet1-&gt;insert_chart('E2', $chart, 3, 3);
</pre>
<p>The parameters $scale_x and $scale_y can be used to scale the inserted image horizontally and vertically:</p>

<pre>    # Scale the width by 120% and the height by 150%
    $worksheet-&gt;insert_chart('E2', $chart, 0, 0, 1.2, 1.5);
</pre>
<p>The easiest way to calculate the required scaling is to create a test chart worksheet with Spreadsheet::WriteExcel. Then open the file, select the chart and drag the corner to get the required size. While holding down the mouse the scale of the resized chart is shown to the left of the formula bar.</p>
<p>See also &quot;ROW HEIGHTS AND WORKSHEET OBJECTS&quot;.</p> <h3>embed_chart($row, $col, $filename, $x, $y, $scale_x, $scale_y)</h3>
<p>This method can be used to insert a externally generated chart into a worksheet. The chart must first be extracted from an existing Excel file. This feature is semi-deprecated in favour of the &quot;native&quot; charts created using &quot;add_chart()&quot;. Read &quot;external_charts.txt&quot; (or &quot;.pod&quot;) in the external_charts directory of the distro for a full explanation.</p>
<p>Here is an example:</p>

<pre>    $worksheet-&gt;embed_chart('B2', 'sales_chart.bin');
</pre>
<p>The $x, $y, $scale_x and $scale_y parameters are optional. See &quot;insert_chart()&quot; above for details.</p> <h3><b>data_validation()</b></h3>
<p>The &quot;data_validation()&quot; method is used to construct an Excel data validation or to limit the user input to a dropdown list of values.</p>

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
<p>See also the &quot;data_validate.pl&quot; program in the examples directory of the distro</p> <h3><b>get_name()</b></h3>
<p>The &quot;get_name()&quot; method is used to retrieve the name of a worksheet. For example:</p>

<pre>    foreach my $sheet ($workbook-&gt;sheets()) {
        print $sheet-&gt;get_name();
    }
</pre>
<p>For reasons related to the design of Spreadsheet::WriteExcel and to the internals of Excel there is no &quot;set_name()&quot; method. The only way to set the worksheet name is via the &quot;add_worksheet()&quot; method.</p> <h3><b>activate()</b></h3>
<p>The &quot;activate()&quot; method is used to specify which worksheet is initially visible in a multi-sheet workbook:</p>

<pre>    $worksheet1 = $workbook-&gt;add_worksheet('To');
    $worksheet2 = $workbook-&gt;add_worksheet('the');
    $worksheet3 = $workbook-&gt;add_worksheet('wind');
    $worksheet3-&gt;activate();
</pre>
<p>This is similar to the Excel VBA activate method. More than one worksheet can be selected via the &quot;select()&quot; method, see below, however only one worksheet can be active.</p>
<p>The default active worksheet is the first worksheet.</p> <h3><b>select()</b></h3>
<p>The &quot;select()&quot; method is used to indicate that a worksheet is selected in a multi-sheet workbook:</p>

<pre>    $worksheet1-&gt;activate();
    $worksheet2-&gt;select();
    $worksheet3-&gt;select();
</pre>
<p>A selected worksheet has its tab highlighted. Selecting worksheets is a way of grouping them together so that, for example, several worksheets could be printed in one go. A worksheet that has been activated via the &quot;activate()&quot; method will also appear as selected.</p> <h3><b>hide()</b></h3>
<p>The &quot;hide()&quot; method is used to hide a worksheet:</p>

<pre>    $worksheet2-&gt;hide();
</pre>
<p>You may wish to hide a worksheet in order to avoid confusing a user with intermediate data or calculations.</p>
<p>A hidden worksheet can not be activated or selected so this method is mutually exclusive with the &quot;activate()&quot; and &quot;select()&quot; methods. In addition, since the first worksheet will default to being the active worksheet, you cannot hide the first worksheet without activating another sheet:</p>

<pre>    $worksheet2-&gt;activate();
    $worksheet1-&gt;hide();
</pre> <h3><b>set_first_sheet()</b></h3>
<p>The &quot;activate()&quot; method determines which worksheet is initially selected. However, if there are a large number of worksheets the selected worksheet may not appear on the screen. To avoid this you can select which is the leftmost visible worksheet using &quot;set_first_sheet()&quot;:</p>

<pre>    for (1..20) {
        $workbook-&gt;add_worksheet;
    }
    $worksheet21 = $workbook-&gt;add_worksheet();
    $worksheet22 = $workbook-&gt;add_worksheet();
    $worksheet21-&gt;set_first_sheet();
    $worksheet22-&gt;activate();
</pre>
<p>This method is not required very often. The default value is the first worksheet.</p> <h3>protect($password)</h3>
<p>The &quot;protect()&quot; method is used to protect a worksheet from modification:</p>

<pre>    $worksheet-&gt;protect();
</pre>
<p>It can be turned off in Excel via the &quot;Tools-&gt;Protection-&gt;Unprotect Sheet&quot; menu command.</p>
<p>The &quot;protect()&quot; method also has the effect of enabling a cell's &quot;locked&quot; and &quot;hidden&quot; properties if they have been set. A &quot;locked&quot; cell cannot be edited. A &quot;hidden&quot; cell will display the results of a formula but not the formula itself. In Excel a cell's locked property is on by default.</p>

<pre>    # Set some format properties
    my $unlocked  = $workbook-&gt;add_format(locked =&gt; 0);
    my $hidden    = $workbook-&gt;add_format(hidden =&gt; 1);
    # Enable worksheet protection
    $worksheet-&gt;protect();
    # This cell cannot be edited, it is locked by default
    $worksheet-&gt;write('A1', '=1+2');
    # This cell can be edited
    $worksheet-&gt;write('A2', '=1+2', $unlocked);
    # The formula in this cell isn't visible
    $worksheet-&gt;write('A3', '=1+2', $hidden);
</pre>
<p>See also the &quot;set_locked&quot; and &quot;set_hidden&quot; format methods in &quot;CELL FORMATTING&quot;.</p>
<p>You can optionally add a password to the worksheet protection:</p>

<pre>    $worksheet-&gt;protect('drowssap');
</pre>
<p>Note, the worksheet level password in Excel provides very weak protection. It does not encrypt your data in any way and it is very easy to deactivate. Therefore, do not use the above method if you wish to protect sensitive data or calculations. However, before you get worried, Excel's own workbook level password protection does provide strong encryption in Excel 97+. For technical reasons this will never be supported by &quot;Spreadsheet::WriteExcel&quot;.</p> <h3>set_selection($first_row, $first_col, $last_row, $last_col)</h3>
<p>This method can be used to specify which cell or cells are selected in a worksheet. The most common requirement is to select a single cell, in which case $last_row and $last_col can be omitted. The active cell within a selected range is determined by the order in which $first and $last are specified. It is also possible to specify a cell or a range using A1 notation. See the note about &quot;Cell notation&quot;.</p>
<p>Examples:</p>

<pre>    $worksheet1-&gt;set_selection(3, 3);       # 1. Cell D4.
    $worksheet2-&gt;set_selection(3, 3, 6, 6); # 2. Cells D4 to G7.
    $worksheet3-&gt;set_selection(6, 6, 3, 3); # 3. Cells G7 to D4.
    $worksheet4-&gt;set_selection('D4');       # Same as 1.
    $worksheet5-&gt;set_selection('D4:G7');    # Same as 2.
    $worksheet6-&gt;set_selection('G7:D4');    # Same as 3.
</pre>
<p>The default cell selections is (0, 0), 'A1'.</p> <h3>set_row($row, $height, $format, $hidden, $level, $collapsed)</h3>
<p>This method can be used to change the default properties of a row. All parameters apart from $row are optional.</p>
<p>The most common use for this method is to change the height of a row:</p>

<pre>    $worksheet-&gt;set_row(0, 20); # Row 1 height set to 20
</pre>
<p>If you wish to set the format without changing the height you can pass &quot;undef&quot; as the height parameter:</p>

<pre>    $worksheet-&gt;set_row(0, undef, $format);
</pre>
<p>The $format parameter will be applied to any cells in the row that don't have a format. For example</p>

<pre>    $worksheet-&gt;set_row(0, undef, $format1);    # Set the format for row 1
    $worksheet-&gt;write('A1', 'Hello');           # Defaults to $format1
    $worksheet-&gt;write('B1', 'Hello', $format2); # Keeps $format2
</pre>
<p>If you wish to define a row format in this way you should call the method before any calls to &quot;write()&quot;. Calling it afterwards will overwrite any format that was previously specified.</p>
<p>The $hidden parameter should be set to 1 if you wish to hide a row. This can be used, for example, to hide intermediary steps in a complicated calculation:</p>

<pre>    $worksheet-&gt;set_row(0, 20,    $format, 1);
    $worksheet-&gt;set_row(1, undef, undef,   1);
</pre>
<p>The $level parameter is used to set the outline level of the row. Outlines are described in &quot;OUTLINES AND GROUPING IN EXCEL&quot;. Adjacent rows with the same outline level are grouped together into a single outline.</p>
<p>The following example sets an outline level of 1 for rows 1 and 2 (zero-indexed):</p>

<pre>    $worksheet-&gt;set_row(1, undef, undef, 0, 1);
    $worksheet-&gt;set_row(2, undef, undef, 0, 1);
</pre>
<p>The $hidden parameter can also be used to hide collapsed outlined rows when used in conjunction with the $level parameter.</p>

<pre>    $worksheet-&gt;set_row(1, undef, undef, 1, 1);
    $worksheet-&gt;set_row(2, undef, undef, 1, 1);
</pre>
<p>For collapsed outlines you should also indicate which row has the collapsed &quot;+&quot; symbol using the optional $collapsed parameter.</p>

<pre>    $worksheet-&gt;set_row(3, undef, undef, 0, 0, 1);
</pre>
<p>For a more complete example see the &quot;outline.pl&quot; and &quot;outline_collapsed.pl&quot; programs in the examples directory of the distro.</p>
<p>Excel allows up to 7 outline levels. Therefore the $level parameter should be in the range &quot;0 &lt;= $level &lt;= 7&quot;.</p> <h3>set_column($first_col, $last_col, $width, $format, $hidden, $level, $collapsed)</h3>
<p>This method can be used to change the default properties of a single column or a range of columns. All parameters apart from $first_col and $last_col are optional.</p>
<p>If &quot;set_column()&quot; is applied to a single column the value of $first_col and $last_col should be the same. In the case where $last_col is zero it is set to the same value as $first_col.</p>
<p>It is also possible, and generally clearer, to specify a column range using the form of A1 notation used for columns. See the note about &quot;Cell notation&quot;.</p>
<p>Examples:</p>

<pre>    $worksheet-&gt;set_column(0, 0,  20); # Column  A   width set to 20
    $worksheet-&gt;set_column(1, 3,  30); # Columns B-D width set to 30
    $worksheet-&gt;set_column('E:E', 20); # Column  E   width set to 20
    $worksheet-&gt;set_column('F:H', 30); # Columns F-H width set to 30
</pre>
<p>The width corresponds to the column width value that is specified in Excel. It is approximately equal to the length of a string in the default font of Arial 10. Unfortunately, there is no way to specify &quot;AutoFit&quot; for a column in the Excel file format. This feature is only available at runtime from within Excel.</p>
<p>As usual the $format parameter is optional, for additional information, see &quot;CELL FORMATTING&quot;. If you wish to set the format without changing the width you can pass &quot;undef&quot; as the width parameter:</p>

<pre>    $worksheet-&gt;set_column(0, 0, undef, $format);
</pre>
<p>The $format parameter will be applied to any cells in the column that don't have a format. For example</p>

<pre>    $worksheet-&gt;set_column('A:A', undef, $format1); # Set format for col 1
    $worksheet-&gt;write('A1', 'Hello');               # Defaults to $format1
    $worksheet-&gt;write('A2', 'Hello', $format2);     # Keeps $format2
</pre>
<p>If you wish to define a column format in this way you should call the method before any calls to &quot;write()&quot;. If you call it afterwards it won't have any effect.</p>
<p>A default row format takes precedence over a default column format</p>

<pre>    $worksheet-&gt;set_row(0, undef,        $format1); # Set format for row 1
    $worksheet-&gt;set_column('A:A', undef, $format2); # Set format for col 1
    $worksheet-&gt;write('A1', 'Hello');               # Defaults to $format1
    $worksheet-&gt;write('A2', 'Hello');               # Defaults to $format2
</pre>
<p>The $hidden parameter should be set to 1 if you wish to hide a column. This can be used, for example, to hide intermediary steps in a complicated calculation:</p>

<pre>    $worksheet-&gt;set_column('D:D', 20,    $format, 1);
    $worksheet-&gt;set_column('E:E', undef, undef,   1);
</pre>
<p>The $level parameter is used to set the outline level of the column. Outlines are described in &quot;OUTLINES AND GROUPING IN EXCEL&quot;. Adjacent columns with the same outline level are grouped together into a single outline.</p>
<p>The following example sets an outline level of 1 for columns B to G:</p>

<pre>    $worksheet-&gt;set_column('B:G', undef, undef, 0, 1);
</pre>
<p>The $hidden parameter can also be used to hide collapsed outlined columns when used in conjunction with the $level parameter.</p>

<pre>    $worksheet-&gt;set_column('B:G', undef, undef, 1, 1);
</pre>
<p>For collapsed outlines you should also indicate which row has the collapsed &quot;+&quot; symbol using the optional $collapsed parameter.</p>

<pre>    $worksheet-&gt;set_column('H:H', undef, undef, 0, 0, 1);
</pre>
<p>For a more complete example see the &quot;outline.pl&quot; and &quot;outline_collapsed.pl&quot; programs in the examples directory of the distro.</p>
<p>Excel allows up to 7 outline levels. Therefore the $level parameter should be in the range &quot;0 &lt;= $level &lt;= 7&quot;.</p> <h3>outline_settings($visible, $symbols_below, $symbols_right, $auto_style)</h3>
<p>The &quot;outline_settings()&quot; method is used to control the appearance of outlines in Excel. Outlines are described in &quot;OUTLINES AND GROUPING IN EXCEL&quot;.</p>
<p>The $visible parameter is used to control whether or not outlines are visible. Setting this parameter to 0 will cause all outlines on the worksheet to be hidden. They can be unhidden in Excel by means of the &quot;Show Outline Symbols&quot; command button. The default setting is 1 for visible outlines.</p>

<pre>    $worksheet-&gt;outline_settings(0);
</pre>
<p>The $symbols_below parameter is used to control whether the row outline symbol will appear above or below the outline level bar. The default setting is 1 for symbols to appear below the outline level bar.</p>
<p>The &quot;symbols_right&quot; parameter is used to control whether the column outline symbol will appear to the left or the right of the outline level bar. The default setting is 1 for symbols to appear to the right of the outline level bar.</p>
<p>The $auto_style parameter is used to control whether the automatic outline generator in Excel uses automatic styles when creating an outline. This has no effect on a file generated by &quot;Spreadsheet::WriteExcel&quot; but it does have an effect on how the worksheet behaves after it is created. The default setting is 0 for &quot;Automatic Styles&quot; to be turned off.</p>
<p>The default settings for all of these parameters correspond to Excel's default parameters.</p>
<p>The worksheet parameters controlled by &quot;outline_settings()&quot; are rarely used.</p> <h3>freeze_panes($row, $col, $top_row, $left_col)</h3>
<p>This method can be used to divide a worksheet into horizontal or vertical regions known as panes and to also &quot;freeze&quot; these panes so that the splitter bars are not visible. This is the same as the &quot;Window-&gt;Freeze Panes&quot; menu command in Excel</p>
<p>The parameters $row and $col are used to specify the location of the split. It should be noted that the split is specified at the top or left of a cell and that the method uses zero based indexing. Therefore to freeze the first row of a worksheet it is necessary to specify the split at row 2 (which is 1 as the zero-based index). This might lead you to think that you are using a 1 based index but this is not the case.</p>
<p>You can set one of the $row and $col parameters as zero if you do not want either a vertical or horizontal split.</p>
<p>Examples:</p>

<pre>    $worksheet-&gt;freeze_panes(1, 0); # Freeze the first row
    $worksheet-&gt;freeze_panes('A2'); # Same using A1 notation
    $worksheet-&gt;freeze_panes(0, 1); # Freeze the first column
    $worksheet-&gt;freeze_panes('B1'); # Same using A1 notation
    $worksheet-&gt;freeze_panes(1, 2); # Freeze first row and first 2 columns
    $worksheet-&gt;freeze_panes('C2'); # Same using A1 notation
</pre>
<p>The parameters $top_row and $left_col are optional. They are used to specify the top-most or left-most visible row or column in the scrolling region of the panes. For example to freeze the first row and to have the scrolling region begin at row twenty:</p>

<pre>    $worksheet-&gt;freeze_panes(1, 0, 20, 0);
</pre>
<p>You cannot use A1 notation for the $top_row and $left_col parameters.</p>
<p>See also the &quot;panes.pl&quot; program in the &quot;examples&quot; directory of the distribution.</p> <h3>split_panes($y, $x, $top_row, $left_col)</h3>
<p>This method can be used to divide a worksheet into horizontal or vertical regions known as panes. This method is different from the &quot;freeze_panes()&quot; method in that the splits between the panes will be visible to the user and each pane will have its own scroll bars.</p>
<p>The parameters $y and $x are used to specify the vertical and horizontal position of the split. The units for $y and $x are the same as those used by Excel to specify row height and column width. However, the vertical and horizontal units are different from each other. Therefore you must specify the $y and $x parameters in terms of the row heights and column widths that you have set or the default values which are 12.75 for a row and 8.43 for a column.</p>
<p>You can set one of the $y and $x parameters as zero if you do not want either a vertical or horizontal split. The parameters $top_row and $left_col are optional. They are used to specify the top-most or left-most visible row or column in the bottom-right pane.</p>
<p>Example:</p>

<pre>    $worksheet-&gt;split_panes(12.75, 0,    1, 0); # First row
    $worksheet-&gt;split_panes(0,     8.43, 0, 1); # First column
    $worksheet-&gt;split_panes(12.75, 8.43, 1, 1); # First row and column
</pre>
<p>You cannot use A1 notation with this method.</p>
<p>See also the &quot;freeze_panes()&quot; method and the &quot;panes.pl&quot; program in the &quot;examples&quot; directory of the distribution.</p>
<p>Note: This &quot;split_panes()&quot; method was called &quot;thaw_panes()&quot; in older versions. The older name is still available for backwards compatibility.</p> <h3>merge_range($first_row, $first_col, $last_row, $last_col, $token, $format, $utf_16_be)</h3>
<p>Merging cells can be achieved by setting the &quot;merge&quot; property of a Format object, see &quot;CELL FORMATTING&quot;. However, this only allows simple Excel5 style horizontal merging which Excel refers to as &quot;center across selection&quot;.</p>
<p>The &quot;merge_range()&quot; method allows you to do Excel97+ style formatting where the cells can contain other types of alignment in addition to the merging:</p>

<pre>    my $format = $workbook-&gt;add_format(
                                        border  =&gt; 6,
                                        valign  =&gt; 'vcenter',
                                        align   =&gt; 'center',
                                      );
    $worksheet-&gt;merge_range('B3:D4', 'Vertical and horizontal', $format);
</pre>
<p><b>WARNING</b>. The format object that is used with a &quot;merge_range()&quot; method call is marked internally as being associated with a merged range. It is a fatal error to use a merged format in a non-merged cell. Instead you should use separate formats for merged and non-merged cells. This restriction will be removed in a future release.</p>
<p>The $utf_16_be parameter is optional, see below.</p>
<p>&quot;merge_range()&quot; writes its $token argument using the worksheet &quot;write()&quot; method. Therefore it will handle numbers, strings, formulas or urls as required.</p>
<p>Setting the &quot;merge&quot; property of the format isn't required when you are using &quot;merge_range()&quot;. In fact using it will exclude the use of any other horizontal alignment option.</p>
<p>On systems with &quot;perl 5.8&quot; and later the &quot;merge_range()&quot; method will also handle strings in &quot;UTF-8&quot; format.</p>

<pre>    $worksheet-&gt;merge_range('B3:D4', &quot;\x{263a}&quot;, $format); # Smiley
</pre>
<p>On earlier Perl systems your can specify &quot;UTF-16BE&quot; worksheet names using an additional optional parameter:</p>

<pre>    my $str = pack 'n', 0x263a;
    $worksheet-&gt;merge_range('B3:D4', $str, $format, 1); # Smiley
</pre>
<p>The full possibilities of this method are shown in the &quot;merge3.pl&quot; to &quot;merge6.pl&quot; programs in the &quot;examples&quot; directory of the distribution.</p> <h3>set_zoom($scale)</h3>
<p>Set the worksheet zoom factor in the range &quot;10 &lt;= $scale &lt;= 400&quot;:</p>

<pre>    $worksheet1-&gt;set_zoom(50);
    $worksheet2-&gt;set_zoom(75);
    $worksheet3-&gt;set_zoom(300);
    $worksheet4-&gt;set_zoom(400);
</pre>
<p>The default zoom factor is 100. You cannot zoom to &quot;Selection&quot; because it is calculated by Excel at run-time.</p>
<p>Note, &quot;set_zoom()&quot; does not affect the scale of the printed page. For that you should use &quot;set_print_scale()&quot;.</p> <h3><b>right_to_left()</b></h3>
<p>The &quot;right_to_left()&quot; method is used to change the default direction of the worksheet from left-to-right, with the A1 cell in the top left, to right-to-left, with the he A1 cell in the top right.</p>

<pre>    $worksheet-&gt;right_to_left();
</pre>
<p>This is useful when creating Arabic, Hebrew or other near or far eastern worksheets that use right-to-left as the default direction.</p> <h3><b>hide_zero()</b></h3>
<p>The &quot;hide_zero()&quot; method is used to hide any zero values that appear in cells.</p>

<pre>    $worksheet-&gt;hide_zero();
</pre>
<p>In Excel this option is found under Tools-&gt;Options-&gt;View.</p> <h3><b>set_tab_color()</b></h3>
<p>The &quot;set_tab_color()&quot; method is used to change the colour of the worksheet tab. This feature is only available in Excel 2002 and later. You can use one of the standard colour names provided by the Format object or a colour index. See &quot;COLOURS IN EXCEL&quot; and the &quot;set_custom_color()&quot; method.</p>

<pre>    $worksheet1-&gt;set_tab_color('red');
    $worksheet2-&gt;set_tab_color(0x0C);
</pre>
<p>See the &quot;tab_colors.pl&quot; program in the examples directory of the distro.</p> <h3>autofilter($first_row, $first_col, $last_row, $last_col)</h3>
<p>This method allows an autofilter to be added to a worksheet. An autofilter is a way of adding drop down lists to the headers of a 2D range of worksheet data. This in turn allow users to filter the data based on simple criteria so that some data is shown and some is hidden.</p>
<p>To add an autofilter to a worksheet:</p>

<pre>    $worksheet-&gt;autofilter(0, 0, 10, 3);
    $worksheet-&gt;autofilter('A1:D11');    # Same as above in A1 notation.
</pre>
<p>Filter conditions can be applied using the &quot;filter_column()&quot; method.</p>
<p>See the &quot;autofilter.pl&quot; program in the examples directory of the distro for a more detailed example.</p> <h3>filter_column($column, $expression)</h3>
<p>The &quot;filter_column&quot; method can be used to filter columns in a autofilter range based on simple conditions.</p>
<p><b>NOTE:</b> It isn't sufficient to just specify the filter condition. You must also hide any rows that don't match the filter condition. Rows are hidden using the &quot;set_row()&quot; &quot;visible&quot; parameter. &quot;Spreadsheet::WriteExcel&quot; cannot do this automatically since it isn't part of the file format. See the &quot;autofilter.pl&quot; program in the examples directory of the distro for an example.</p>
<p>The conditions for the filter are specified using simple expressions:</p>

<pre>    $worksheet-&gt;filter_column('A', 'x &gt; 2000');
    $worksheet-&gt;filter_column('B', 'x &gt; 2000 and x &lt; 5000');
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
<p>Top 10 style filters can be specified using a expression like the following:</p>

<pre>    Top|Bottom 1-500 Items|%
</pre>
<p>For example:</p>

<pre>    'Top    10 Items'
    'Bottom  5 Items'
    'Top    25 %'
    'Bottom 50 %'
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
<p>Also, note that a filter condition can only be applied to a column in a range specified by the &quot;autofilter()&quot; Worksheet method.</p>
<p>See the &quot;autofilter.pl&quot; program in the examples directory of the distro for a more detailed example.</p> <h2>PAGE SET-UP METHODS</h2>
<p>Page set-up methods affect the way that a worksheet looks when it is printed. They control features such as page headers and footers and margins. These methods are really just standard worksheet methods. They are documented here in a separate section for the sake of clarity.</p>
<p>The following methods are available for page set-up:</p>

<pre>    set_landscape()
    set_portrait()
    set_page_view()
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
    set_h_pagebreaks()
    set_v_pagebreaks()
</pre>
<p>A common requirement when working with Spreadsheet::WriteExcel is to apply the same page set-up features to all of the worksheets in a workbook. To do this you can use the &quot;sheets()&quot; method of the &quot;workbook&quot; class to access the array of worksheets in a workbook:</p>

<pre>    foreach $worksheet ($workbook-&gt;sheets()) {
       $worksheet-&gt;set_landscape();
    }
</pre> <h3><b>set_landscape()</b></h3>
<p>This method is used to set the orientation of a worksheet's printed page to landscape:</p>

<pre>    $worksheet-&gt;set_landscape(); # Landscape mode
</pre> <h3><b>set_portrait()</b></h3>
<p>This method is used to set the orientation of a worksheet's printed page to portrait. The default worksheet orientation is portrait, so you won't generally need to call this method.</p>

<pre>    $worksheet-&gt;set_portrait(); # Portrait mode
</pre> <h3><b>set_page_view()</b></h3>
<p>This method is used to display the worksheet in &quot;Page View&quot; mode. This is currently only supported by Mac Excel, where it is the default.</p>

<pre>    $worksheet-&gt;set_page_view();
</pre> <h3>set_paper($index)</h3>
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

<pre>    $worksheet-&gt;set_paper(1); # US Letter
    $worksheet-&gt;set_paper(9); # A4
</pre>
<p>If you do not specify a paper type the worksheet will print using the printer's default paper.</p> <h3><b>center_horizontally()</b></h3>
<p>Center the worksheet data horizontally between the margins on the printed page:</p>

<pre>    $worksheet-&gt;center_horizontally();
</pre> <h3><b>center_vertically()</b></h3>
<p>Center the worksheet data vertically between the margins on the printed page:</p>

<pre>    $worksheet-&gt;center_vertically();
</pre> <h3>set_margins($inches)</h3>
<p>There are several methods available for setting the worksheet margins on the printed page:</p>

<pre>    set_margins()        # Set all margins to the same value
    set_margins_LR()     # Set left and right margins to the same value
    set_margins_TB()     # Set top and bottom margins to the same value
    set_margin_left();   # Set left margin
    set_margin_right();  # Set right margin
    set_margin_top();    # Set top margin
    set_margin_bottom(); # Set bottom margin
</pre>
<p>All of these methods take a distance in inches as a parameter. Note: 1 inch = 25.4mm. ;-) The default left and right margin is 0.75 inch. The default top and bottom margin is 1.00 inch.</p> <h3>set_header($string, $margin)</h3>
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
<p>You can specify the font size of a section of the text by prefixing it with the control character &amp;n where &quot;n&quot; is the font size:</p>

<pre>    $worksheet1-&gt;set_header('&amp;C&amp;30Hello Big'  );
    $worksheet2-&gt;set_header('&amp;C&amp;10Hello Small');
</pre>
<p>You can specify the font of a section of the text by prefixing it with the control sequence &quot;&amp;&quot;font,style&quot;&quot; where &quot;fontname&quot; is a font name such as &quot;Courier New&quot; or &quot;Times New Roman&quot; and &quot;style&quot; is one of the standard Windows font descriptions: &quot;Regular&quot;, &quot;Italic&quot;, &quot;Bold&quot; or &quot;Bold Italic&quot;:</p>

<pre>    $worksheet1-&gt;set_header('&amp;C&amp;&quot;Courier New,Italic&quot;Hello');
    $worksheet2-&gt;set_header('&amp;C&amp;&quot;Courier New,Bold Italic&quot;Hello');
    $worksheet3-&gt;set_header('&amp;C&amp;&quot;Times New Roman,Regular&quot;Hello');
</pre>
<p>It is possible to combine all of these features together to create sophisticated headers and footers. As an aid to setting up complicated headers and footers you can record a page set-up as a macro in Excel and look at the format strings that VBA produces. Remember however that VBA uses two double quotes &quot;&quot; to indicate a single double quote. For the last example above the equivalent VBA code looks like this:</p>

<pre>    .LeftHeader   = &quot;&quot;
    .CenterHeader = &quot;&amp;&quot;&quot;Times New Roman,Regular&quot;&quot;Hello&quot;
    .RightHeader  = &quot;&quot;
</pre>
<p>To include a single literal ampersand &quot;&amp;&quot; in a header or footer you should use a double ampersand &quot;&amp;&amp;&quot;:</p>

<pre>    $worksheet1-&gt;set_header('&amp;CCuriouser &amp;&amp; Curiouser - Attorneys at Law');
</pre>
<p>As stated above the margin parameter is optional. As with the other margins the value should be in inches. The default header and footer margin is 0.50 inch. The header and footer margin size can be set as follows:</p>

<pre>    $worksheet-&gt;set_header('&amp;CHello', 0.75);
</pre>
<p>The header and footer margins are independent of the top and bottom margins.</p>
<p>Note, the header or footer string must be less than 255 characters. Strings longer than this will not be written and a warning will be generated.</p>
<p>On systems with &quot;perl 5.8&quot; and later the &quot;set_header()&quot; method can also handle Unicode strings in &quot;UTF-8&quot; format.</p>

<pre>    $worksheet-&gt;set_header(&quot;&amp;C\x{263a}&quot;)
</pre>
<p>See, also the &quot;headers.pl&quot; program in the &quot;examples&quot; directory of the distribution.</p> <h3><b>set_footer()</b></h3>
<p>The syntax of the &quot;set_footer()&quot; method is the same as &quot;set_header()&quot;, see above.</p> <h3>repeat_rows($first_row, $last_row)</h3>
<p>Set the number of rows to repeat at the top of each printed page.</p>
<p>For large Excel documents it is often desirable to have the first row or rows of the worksheet print out at the top of each page. This can be achieved by using the &quot;repeat_rows()&quot; method. The parameters $first_row and $last_row are zero based. The $last_row parameter is optional if you only wish to specify one row:</p>

<pre>    $worksheet1-&gt;repeat_rows(0);    # Repeat the first row
    $worksheet2-&gt;repeat_rows(0, 1); # Repeat the first two rows
</pre> <h3>repeat_columns($first_col, $last_col)</h3>
<p>Set the columns to repeat at the left hand side of each printed page.</p>
<p>For large Excel documents it is often desirable to have the first column or columns of the worksheet print out at the left hand side of each page. This can be achieved by using the &quot;repeat_columns()&quot; method. The parameters $first_column and $last_column are zero based. The $last_column parameter is optional if you only wish to specify one column. You can also specify the columns using A1 column notation, see the note about &quot;Cell notation&quot;.</p>

<pre>    $worksheet1-&gt;repeat_columns(0);     # Repeat the first column
    $worksheet2-&gt;repeat_columns(0, 1);  # Repeat the first two columns
    $worksheet3-&gt;repeat_columns('A:A'); # Repeat the first column
    $worksheet4-&gt;repeat_columns('A:B'); # Repeat the first two columns
</pre> <h3>hide_gridlines($option)</h3>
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
<p>The headers are the letters and numbers at the top and the left of the worksheet. Since these headers serve mainly as a indication of position on the worksheet they generally do not appear on the printed page. If you wish to have them printed you can use the &quot;print_row_col_headers()&quot; method :</p>

<pre>    $worksheet-&gt;print_row_col_headers();
</pre>
<p>Do not confuse these headers with page headers as described in the &quot;set_header()&quot; section above.</p> <h3>print_area($first_row, $first_col, $last_row, $last_col)</h3>
<p>This method is used to specify the area of the worksheet that will be printed. All four parameters must be specified. You can also use A1 notation, see the note about &quot;Cell notation&quot;.</p>

<pre>    $worksheet1-&gt;print_area('A1:H20');    # Cells A1 to H20
    $worksheet2-&gt;print_area(0, 0, 19, 7); # The same
    $worksheet2-&gt;print_area('A:H');       # Columns A to H if rows have data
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
</pre> <h3>fit_to_pages($width, $height)</h3>
<p>The &quot;fit_to_pages()&quot; method is used to fit the printed area to a specific number of pages both vertically and horizontally. If the printed area exceeds the specified number of pages it will be scaled down to fit. This guarantees that the printed area will always appear on the specified number of pages even if the page size or margins change.</p>

<pre>    $worksheet1-&gt;fit_to_pages(1, 1); # Fit to 1x1 pages
    $worksheet2-&gt;fit_to_pages(2, 1); # Fit to 2x1 pages
    $worksheet3-&gt;fit_to_pages(1, 2); # Fit to 1x2 pages
</pre>
<p>The print area can be defined using the &quot;print_area()&quot; method as described above.</p>
<p>A common requirement is to fit the printed output to <i>n</i> pages wide but have the height be as long as necessary. To achieve this set the $height to zero or leave it blank:</p>

<pre>    $worksheet1-&gt;fit_to_pages(1, 0); # 1 page wide and as long as necessary
    $worksheet2-&gt;fit_to_pages(1);    # The same
</pre>
<p>Note that although it is valid to use both &quot;fit_to_pages()&quot; and &quot;set_print_scale()&quot; on the same worksheet only one of these options can be active at a time. The last method call made will set the active option.</p>
<p>Note that &quot;fit_to_pages()&quot; will override any manual page breaks that are defined in the worksheet.</p> <h3>set_start_page($start_page)</h3>
<p>The &quot;set_start_page()&quot; method is used to set the number of the starting page when the worksheet is printed out. The default value is 1.</p>

<pre>    $worksheet-&gt;set_start_page(2);
</pre> <h3>set_print_scale($scale)</h3>
<p>Set the scale factor of the printed page. Scale factors in the range &quot;10 &lt;= $scale &lt;= 400&quot; are valid:</p>

<pre>    $worksheet1-&gt;set_print_scale(50);
    $worksheet2-&gt;set_print_scale(75);
    $worksheet3-&gt;set_print_scale(300);
    $worksheet4-&gt;set_print_scale(400);
</pre>
<p>The default scale factor is 100. Note, &quot;set_print_scale()&quot; does not affect the scale of the visible page in Excel. For that you should use &quot;set_zoom()&quot;.</p>
<p>Note also that although it is valid to use both &quot;fit_to_pages()&quot; and &quot;set_print_scale()&quot; on the same worksheet only one of these options can be active at a time. The last method call made will set the active option.</p> <h3>set_h_pagebreaks(@breaks)</h3>
<p>Add horizontal page breaks to a worksheet. A page break causes all the data that follows it to be printed on the next page. Horizontal page breaks act between rows. To create a page break between rows 20 and 21 you must specify the break at row 21. However in zero index notation this is actually row 20. So you can pretend for a small while that you are using 1 index notation:</p>

<pre>    $worksheet1-&gt;set_h_pagebreaks(20); # Break between row 20 and 21
</pre>
<p>The &quot;set_h_pagebreaks()&quot; method will accept a list of page breaks and you can call it more than once:</p>

<pre>    $worksheet2-&gt;set_h_pagebreaks( 20,  40,  60,  80, 100); # Add breaks
    $worksheet2-&gt;set_h_pagebreaks(120, 140, 160, 180, 200); # Add some more
</pre>
<p>Note: If you specify the &quot;fit to page&quot; option via the &quot;fit_to_pages()&quot; method it will override all manual page breaks.</p>
<p>There is a silent limitation of about 1000 horizontal page breaks per worksheet in line with an Excel internal limitation.</p> <h3>set_v_pagebreaks(@breaks)</h3>
<p>Add vertical page breaks to a worksheet. A page break causes all the data that follows it to be printed on the next page. Vertical page breaks act between columns. To create a page break between columns 20 and 21 you must specify the break at column 21. However in zero index notation this is actually column 20. So you can pretend for a small while that you are using 1 index notation:</p>

<pre>    $worksheet1-&gt;set_v_pagebreaks(20); # Break between column 20 and 21
</pre>
<p>The &quot;set_v_pagebreaks()&quot; method will accept a list of page breaks and you can call it more than once:</p>

<pre>    $worksheet2-&gt;set_v_pagebreaks( 20,  40,  60,  80, 100); # Add breaks
    $worksheet2-&gt;set_v_pagebreaks(120, 140, 160, 180, 200); # Add some more
</pre>
<p>Note: If you specify the &quot;fit to page&quot; option via the &quot;fit_to_pages()&quot; method it will override all manual page breaks.</p> <h2>CELL FORMATTING</h2>
<p>This section describes the methods and properties that are available for formatting cells in Excel. The properties of a cell that can be formatted include: fonts, colours, patterns, borders, alignment and number formatting.</p> <h3>Creating and using a Format object</h3>
<p>Cell formatting is defined through a Format object. Format objects are created by calling the workbook &quot;add_format()&quot; method as follows:</p>

<pre>    my $format1 = $workbook-&gt;add_format();       # Set properties later
    my $format2 = $workbook-&gt;add_format(%props); # Set at creation
</pre>
<p>The format object holds all the formatting properties that can be applied to a cell, a row or a column. The process of setting these properties is discussed in the next section.</p>
<p>Once a Format object has been constructed and its properties have been set it can be passed as an argument to the worksheet &quot;write&quot; methods as follows:</p>

<pre>    $worksheet-&gt;write(0, 0, 'One', $format);
    $worksheet-&gt;write_string(1, 0, 'Two', $format);
    $worksheet-&gt;write_number(2, 0, 3, $format);
    $worksheet-&gt;write_blank(3, 0, $format);
</pre>
<p>Formats can also be passed to the worksheet &quot;set_row()&quot; and &quot;set_column()&quot; methods to define the default property for a row or column.</p>

<pre>    $worksheet-&gt;set_row(0, 15, $format);
    $worksheet-&gt;set_column(0, 0, 15, $format);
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
</pre>
<p>There are two ways of setting Format properties: by using the object method interface or by setting the property directly. For example, a typical use of the method interface would be as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color('red');
</pre>
<p>By comparison the properties can be set directly by passing a hash of properties to the Format constructor:</p>

<pre>    my $format = $workbook-&gt;add_format(bold =&gt; 1, color =&gt; 'red');
</pre>
<p>or after the Format has been constructed by means of the &quot;set_format_properties()&quot; method as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_format_properties(bold =&gt; 1, color =&gt; 'red');
</pre>
<p>You can also store the properties in one or more named hashes and pass them to the required method:</p>

<pre>    my %font    = (
                    font  =&gt; 'Arial',
                    size  =&gt; 12,
                    color =&gt; 'blue',
                    bold  =&gt; 1,
                  );
    my %shading = (
                    bg_color =&gt; 'green',
                    pattern  =&gt; 1,
                  );
    my $format1 = $workbook-&gt;add_format(%font);           # Font only
    my $format2 = $workbook-&gt;add_format(%font, %shading); # Font and shading
</pre>
<p>The provision of two ways of setting properties might lead you to wonder which is the best way. The method mechanism may be better is you prefer setting properties via method calls (which the author did when the code was first written) otherwise passing properties to the constructor has proved to be a little more flexible and self documenting in practice. An additional advantage of working with property hashes is that it allows you to share formatting between workbook objects as shown in the example above.</p>
<p>The Perl/Tk style of adding properties is also supported:</p>

<pre>    my %font    = (
                    -font      =&gt; 'Arial',
                    -size      =&gt; 12,
                    -color     =&gt; 'blue',
                    -bold      =&gt; 1,
                  );
</pre> <h3>Working with formats</h3>
<p>The default format is Arial 10 with all other properties off.</p>
<p>Each unique format in Spreadsheet::WriteExcel must have a corresponding Format object. It isn't possible to use a Format with a <b>write()</b> method and then redefine the Format for use at a later stage. This is because a Format is applied to a cell not in its current state but in its final state. Consider the following example:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color('red');
    $worksheet-&gt;write('A1', 'Cell A1', $format);
    $format-&gt;set_color('green');
    $worksheet-&gt;write('B1', 'Cell B1', $format);
</pre>
<p>Cell A1 is assigned the Format $format which is initially set to the colour red. However, the colour is subsequently set to green. When Excel displays Cell A1 it will display the final state of the Format which in this case will be the colour green.</p>
<p>In general a method call without an argument will turn a property on, for example:</p>

<pre>    my $format1 = $workbook-&gt;add_format();
    $format1-&gt;set_bold();  # Turns bold on
    $format1-&gt;set_bold(1); # Also turns bold on
    $format1-&gt;set_bold(0); # Turns bold off
</pre> <h2>FORMAT METHODS</h2>
<p>The Format object methods are described in more detail in the following sections. In addition, there is a Perl program called &quot;formats.pl&quot; in the &quot;examples&quot; directory of the WriteExcel distribution. This program creates an Excel workbook called &quot;formats.xls&quot; which contains examples of almost all the format types.</p>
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
</pre>
<p>The above methods can also be applied directly as properties. For example &quot;$format-&gt;set_bold()&quot; is equivalent to &quot;$workbook-&gt;add_format(bold =&gt; 1)&quot;.</p> <h3>set_format_properties(%properties)</h3>
<p>The properties of an existing Format object can be also be set by means of &quot;set_format_properties()&quot;:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_format_properties(bold =&gt; 1, color =&gt; 'red');
</pre>
<p>However, this method is here mainly for legacy reasons. It is preferable to set the properties in the format constructor:</p>

<pre>    my $format = $workbook-&gt;add_format(bold =&gt; 1, color =&gt; 'red');
</pre> <h3>set_font($fontname)</h3>
<pre>    Default state:      Font is Arial
    Default action:     None
    Valid args:         Any valid font name
</pre>
<p>Specify the font used:</p>

<pre>    $format-&gt;set_font('Times New Roman');
</pre>
<p>Excel can only display fonts that are installed on the system that it is running on. Therefore it is best to use the fonts that come as standard such as 'Arial', 'Times New Roman' and 'Courier New'. See also the Fonts worksheet created by formats.pl</p> <h3><b>set_size()</b></h3>
<pre>    Default state:      Font size is 10
    Default action:     Set font size to 1
    Valid args:         Integer values from 1 to as big as your screen.
</pre>
<p>Set the font size. Excel adjusts the height of a row to accommodate the largest font size in the row. You can also explicitly specify the height of a row using the <b>set_row()</b> worksheet method.</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_size(30);
</pre> <h3><b>set_color()</b></h3>
<pre>    Default state:      Excels default color, usually black
    Default action:     Set the default color
    Valid args:         Integers from 8..63 or the following strings:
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
<p>Set the font colour. The &quot;set_color()&quot; method is used as follows:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_color('red');
    $worksheet-&gt;write(0, 0, 'wheelbarrow', $format);
</pre>
<p>Note: The &quot;set_color()&quot; method is used to set the colour of the font in a cell. To set the colour of a cell use the &quot;set_bg_color()&quot; and &quot;set_pattern()&quot; methods.</p>
<p>For additional examples see the 'Named colors' and 'Standard colors' worksheets created by formats.pl in the examples directory.</p>
<p>See also &quot;COLOURS IN EXCEL&quot;.</p> <h3><b>set_bold()</b></h3>
<pre>    Default state:      bold is off
    Default action:     Turn bold on
    Valid args:         0, 1 [1]
</pre>
<p>Set the bold property of the font:</p>

<pre>    $format-&gt;set_bold();  # Turn bold on
</pre>
<p>[1] Actually, values in the range 100..1000 are also valid. 400 is normal, 700 is bold and 1000 is very bold indeed. It is probably best to set the value to 1 and use normal bold.</p> <h3><b>set_italic()</b></h3>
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
<p>Set the superscript/subscript property of the font. This format is currently not very useful.</p> <h3><b>set_font_outline()</b></h3>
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
    $format1-&gt;set_num_format('d mmm yyyy'); # Format string
    $format2-&gt;set_num_format(0x0f);         # Format index
    $worksheet-&gt;write(0, 0, 36892.521, $format1);      # 1 Jan 2001
    $worksheet-&gt;write(0, 0, 36892.521, $format2);      # 1-Jan-01
</pre>
<p>Using format strings you can define very sophisticated formatting of numbers.</p>

<pre>    $format01-&gt;set_num_format('0.000');
    $worksheet-&gt;write(0,  0, 3.1415926, $format01);    # 3.142
    $format02-&gt;set_num_format('#,##0');
    $worksheet-&gt;write(1,  0, 1234.56,   $format02);    # 1,235
    $format03-&gt;set_num_format('#,##0.00');
    $worksheet-&gt;write(2,  0, 1234.56,   $format03);    # 1,234.56
    $format04-&gt;set_num_format('$0.00');
    $worksheet-&gt;write(3,  0, 49.99,     $format04);    # $49.99
    # Note you can use other currency symbols such as the pound or yen as well.
    # Other currencies may require the use of Unicode.
    $format07-&gt;set_num_format('mm/dd/yy');
    $worksheet-&gt;write(6,  0, 36892.521, $format07);    # 01/01/01
    $format08-&gt;set_num_format('mmm d yyyy');
    $worksheet-&gt;write(7,  0, 36892.521, $format08);    # Jan 1 2001
    $format09-&gt;set_num_format('d mmmm yyyy');
    $worksheet-&gt;write(8,  0, 36892.521, $format09);    # 1 January 2001
    $format10-&gt;set_num_format('dd/mm/yyyy hh:mm AM/PM');
    $worksheet-&gt;write(9,  0, 36892.521, $format10);    # 01/01/2001 12:30 AM
    $format11-&gt;set_num_format('0 &quot;dollar and&quot; .00 &quot;cents&quot;');
    $worksheet-&gt;write(10, 0, 1.87,      $format11);    # 1 dollar and .87 cents
    # Conditional formatting
    $format12-&gt;set_num_format('[Green]General;[Red]-General;General');
    $worksheet-&gt;write(11, 0, 123,       $format12);    # &gt; 0 Green
    $worksheet-&gt;write(12, 0, -45,       $format12);    # &lt; 0 Red
    $worksheet-&gt;write(13, 0, 0,         $format12);    # = 0 Default colour
    # Zip code
    $format13-&gt;set_num_format('00000');
    $worksheet-&gt;write(14, 0, '01209',   $format13);
</pre>
<p>The number system used for dates is described in &quot;DATES AND TIME IN EXCEL&quot;.</p>
<p>The colour format should have one of the following values:</p>

<pre>    [Black] [Blue] [Cyan] [Green] [Magenta] [Red] [White] [Yellow]
</pre>
<p>Alternatively you can specify the colour based on a colour index as follows: &quot;[Color n]&quot;, where n is a standard Excel colour index - 7. See the 'Standard colors' worksheet created by formats.pl.</p>
<p>For more information refer to the documentation on formatting in the &quot;docs&quot; directory of the Spreadsheet::WriteExcel distro, the Excel on-line help or &lt;http://office.microsoft.com/en-gb/assistance/HP051995001033.aspx&gt;.</p>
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
<p>Note 2. In Excel 5 the dollar sign appears as a dollar sign. In Excel 97-2000 it appears as the defined local currency symbol.</p>
<p>Note 3. The red negative numeric formats display slightly differently in Excel 5 and Excel 97-2000.</p> <h3><b>set_locked()</b></h3>
<pre>    Default state:      Cell locking is on
    Default action:     Turn locking on
    Valid args:         0, 1
</pre>
<p>This property can be used to prevent modification of a cells contents. Following Excel's convention, cell locking is turned on by default. However, it only has an effect if the worksheet has been protected, see the worksheet &quot;protect()&quot; method.</p>

<pre>    my $locked  = $workbook-&gt;add_format();
    $locked-&gt;set_locked(1); # A non-op
    my $unlocked = $workbook-&gt;add_format();
    $locked-&gt;set_locked(0);
    # Enable worksheet protection
    $worksheet-&gt;protect();
    # This cell cannot be edited.
    $worksheet-&gt;write('A1', '=1+2', $locked);
    # This cell can be edited.
    $worksheet-&gt;write('A2', '=1+2', $unlocked);
</pre>
<p>Note: This offers weak protection even with a password, see the note in relation to the &quot;protect()&quot; method.</p> <h3><b>set_hidden()</b></h3>
<pre>    Default state:      Formula hiding is off
    Default action:     Turn hiding on
    Valid args:         0, 1
</pre>
<p>This property is used to hide a formula while still displaying its result. This is generally used to hide complex calculations from end users who are only interested in the result. It only has an effect if the worksheet has been protected, see the worksheet &quot;protect()&quot; method.</p>

<pre>    my $hidden = $workbook-&gt;add_format();
    $hidden-&gt;set_hidden();
    # Enable worksheet protection
    $worksheet-&gt;protect();
    # The formula in this cell isn't visible
    $worksheet-&gt;write('A1', '=1+2', $hidden);
</pre>
<p>Note: This offers weak protection even with a password, see the note in relation to the &quot;protect()&quot; method.</p> <h3><b>set_align()</b></h3>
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
    $format-&gt;set_align('center');
    $format-&gt;set_align('vcenter');
    $worksheet-&gt;set_row(0, 30);
    $worksheet-&gt;write(0, 0, 'X', $format);
</pre>
<p>Text can be aligned across two or more adjacent cells using the &quot;center_across&quot; property. However, for genuine merged cells it is better to use the &quot;merge_range()&quot; worksheet method.</p>
<p>The &quot;vjustify&quot; (vertical justify) option can be used to provide automatic text wrapping in a cell. The height of the cell will be adjusted to accommodate the wrapped text. To specify where the text wraps use the &quot;set_text_wrap()&quot; method.</p>
<p>For further examples see the 'Alignment' worksheet created by formats.pl.</p> <h3><b>set_center_across()</b></h3>
<pre>    Default state:      Center across selection is off
    Default action:     Turn center across on
    Valid args:         1
</pre>
<p>Text can be aligned across two or more adjacent cells using the &quot;set_center_across()&quot; method. This is an alias for the &quot;set_align('center_across')&quot; method call.</p>
<p>Only one cell should contain the text, the other cells should be blank:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_center_across();
    $worksheet-&gt;write(1, 1, 'Center across selection', $format);
    $worksheet-&gt;write_blank(1, 2, $format);
</pre>
<p>See also the &quot;merge1.pl&quot; to &quot;merge6.pl&quot; programs in the &quot;examples&quot; directory and the &quot;merge_range()&quot; method.</p> <h3><b>set_text_wrap()</b></h3>
<pre>    Default state:      Text wrap is off
    Default action:     Turn text wrap on
    Valid args:         0, 1
</pre>
<p>Here is an example using the text wrap property, the escape character &quot;\n&quot; is used to indicate the end of line:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_text_wrap();
    $worksheet-&gt;write(0, 0, &quot;It's\na bum\nwrap&quot;, $format);
</pre>
<p>Excel will adjust the height of the row to accommodate the wrapped text. A similar effect can be obtained without newlines using the &quot;set_align('vjustify')&quot; method. See the &quot;textwrap.pl&quot; program in the &quot;examples&quot; directory.</p> <h3><b>set_rotation()</b></h3>
<pre>    Default state:      Text rotation is off
    Default action:     None
    Valid args:         Integers in the range -90 to 90 and 270
</pre>
<p>Set the rotation of the text in a cell. The rotation can be any angle in the range -90 to 90 degrees.</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_rotation(30);
    $worksheet-&gt;write(0, 0, 'This text is rotated', $format);
</pre>
<p>The angle 270 is also supported. This indicates text where the letters run from top to bottom.</p> <h3><b>set_indent()</b></h3>
<pre>    Default state:      Text indentation is off
    Default action:     Indent text 1 level
    Valid args:         Positive integers
</pre>
<p>This method can be used to indent text. The argument, which should be an integer, is taken as the level of indentation:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_indent(2);
    $worksheet-&gt;write(0, 0, 'This text is indented', $format);
</pre>
<p>Indentation is a horizontal alignment property. It will override any other horizontal properties but it can be used in conjunction with vertical properties.</p> <h3><b>set_shrink()</b></h3>
<pre>    Default state:      Text shrinking is off
    Default action:     Turn &quot;shrink to fit&quot; on
    Valid args:         1
</pre>
<p>This method can be used to shrink text so that it fits in a cell.</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_shrink();
    $worksheet-&gt;write(0, 0, 'Honey, I shrunk the text!', $format);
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
<p>The &quot;set_bg_color()&quot; method can be used to set the background colour of a pattern. Patterns are defined via the &quot;set_pattern()&quot; method. If a pattern hasn't been defined then a solid fill pattern is used as the default.</p>
<p>Here is an example of how to set up a solid fill in a cell:</p>

<pre>    my $format = $workbook-&gt;add_format();
    $format-&gt;set_pattern(); # This is optional when using a solid fill
    $format-&gt;set_bg_color('green');
    $worksheet-&gt;write('A1', 'Ray', $format);
</pre>
<p>For further examples see the 'Patterns' worksheet created by formats.pl.</p> <h3><b>set_fg_color()</b></h3>
<pre>    Default state:      Color is off
    Default action:     Solid fill.
    Valid args:         See set_color()
</pre>
<p>The &quot;set_fg_color()&quot; method can be used to set the foreground colour of a pattern.</p>
<p>For further examples see the 'Patterns' worksheet created by formats.pl.</p> <h3><b>set_border()</b></h3>
<pre>    Also applies to:    set_bottom()
                        set_top()
                        set_left()
                        set_right()
    Default state:      Border is off
    Default action:     Set border type 1
    Valid args:         0-13, See below.
</pre>
<p>A cell border is comprised of a border on the bottom, top, left and right. These can be set to the same value using &quot;set_border()&quot; or individually using the relevant method calls shown above.</p>
<p>The following shows the border styles sorted by Spreadsheet::WriteExcel index number:</p>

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
<p>Set the colour of the cell borders. A cell border is comprised of a border on the bottom, top, left and right. These can be set to the same colour using &quot;set_border_color()&quot; or individually using the relevant method calls shown above. Examples of the border styles and colours are shown in the 'Borders' worksheet created by formats.pl.</p> <h3>copy($format)</h3>
<p>This method is used to copy all of the properties from one Format object to another:</p>

<pre>    my $lorry1 = $workbook-&gt;add_format();
    $lorry1-&gt;set_bold();
    $lorry1-&gt;set_italic();
    $lorry1-&gt;set_color('red');    # lorry1 is bold, italic and red
    my $lorry2 = $workbook-&gt;add_format();
    $lorry2-&gt;copy($lorry1);
    $lorry2-&gt;set_color('yellow'); # lorry2 is bold, italic and yellow
</pre>
<p>The &quot;copy()&quot; method is only useful if you are using the method interface to Format properties. It generally isn't required if you are setting Format properties directly using hashes.</p>
<p>Note: this is not a copy constructor, both objects must exist prior to copying.</p> <h2>UNICODE IN EXCEL</h2>
<p>The following is a brief introduction to handling Unicode in &quot;Spreadsheet::WriteExcel&quot;.</p>
<p><i>For a more general introduction to Unicode handling in Perl see</i> perlunitut and perluniintro.</p>
<p>When using Spreadsheet::WriteExcel the best and easiest way to write unicode strings to an Excel file is to use &quot;UTF-8&quot; encoded strings and perl 5.8 (or later). Spreadsheet::WriteExcel also allows you to write unicode strings using older perls but it generally requires more work, as explained below.</p>
<p>Internally, Excel encodes unicode data as &quot;UTF-16LE&quot; (where LE means little-endian). If you are using perl 5.8+ then Spreadsheet::WriteExcel will convert &quot;UTF-8&quot; strings to &quot;UTF-16LE&quot; when required. No further intervention is required from the programmer, for example:</p>

<pre>    # perl 5.8+ example:
    my $smiley = &quot;\x{263A}&quot;;
    $worksheet-&gt;write('A1', 'Hello world'); # ASCII
    $worksheet-&gt;write('A2', $smiley);       # UTF-8
</pre>
<p>Spreadsheet::WriteExcel also lets you write unicode data as &quot;UTF-16&quot;. Since the majority of CPAN modules default to &quot;UTF-16BE&quot; (big-endian) Spreadsheet::WriteExcel also uses &quot;UTF-16BE&quot; and converts it internally to &quot;UTF-16LE&quot;:</p>

<pre>    # perl 5.005 example:
    my $smiley = pack 'n', 0x263A;
    $worksheet-&gt;write               ('A3', 'Hello world'); # ASCII
    $worksheet-&gt;write_utf16be_string('A4', $smiley);       # UTF-16
</pre>
<p>Although the above examples look similar there is an important difference. With &quot;uft8&quot; and perl 5.8+ Spreadsheet::WriteExcel treats &quot;UTF-8&quot; strings in exactly the same way as any other string. However, with &quot;UTF16&quot; data we need to distinguish it from other strings either by calling a separate function or by passing an additional flag to indicate the data type.</p>
<p>If you are dealing with non-ASCII characters that aren't in &quot;UTF-8&quot; then perl 5.8+ provides useful tools in the guise of the &quot;Encode&quot; module to help you to convert to the required format. For example:</p>

<pre>    use Encode 'decode';
    my $string = 'some string with koi8-r characters';
       $string = decode('koi8-r', $string); # koi8-r to utf8
</pre>
<p>Alternatively you can read data from an encoded file and convert it to &quot;UTF-8&quot; as you read it in:</p>

<pre>    my $file = 'unicode_koi8r.txt';
    open FH, '&lt;:encoding(koi8-r)', $file  or die &quot;Couldn't open $file: $!\n&quot;;
    my $row = 0;
    while (&lt;FH&gt;) {
        # Data read in is now in utf8 format.
        chomp;
        $worksheet-&gt;write($row++, 0,  $_);
    }
</pre>
<p>These methodologies are explained in more detail in perlunitut, perluniintro and perlunicode.</p>
<p>See also the &quot;unicode_*.pl&quot; programs in the examples directory of the distro.</p> <h2>COLOURS IN EXCEL</h2>
<p>Excel provides a colour palette of 56 colours. In Spreadsheet::WriteExcel these colours are accessed via their palette index in the range 8..63. This index is used to set the colour of fonts, cell patterns and cell borders. For example:</p>

<pre>    my $format = $workbook-&gt;add_format(
                                        color =&gt; 12, # index for blue
                                        font  =&gt; 'Arial',
                                        size  =&gt; 12,
                                        bold  =&gt; 1,
                                     );
</pre>
<p>The most commonly used colours can also be accessed by name. The name acts as a simple alias for the colour index:</p>

<pre>    black     =&gt;    8
    blue      =&gt;   12
    brown     =&gt;   16
    cyan      =&gt;   15
    gray      =&gt;   23
    green     =&gt;   17
    lime      =&gt;   11
    magenta   =&gt;   14
    navy      =&gt;   18
    orange    =&gt;   53
    pink      =&gt;   33
    purple    =&gt;   20
    red       =&gt;   10
    silver    =&gt;   22
    white     =&gt;    9
    yellow    =&gt;   13
</pre>
<p>For example:</p>

<pre>    my $font = $workbook-&gt;add_format(color =&gt; 'red');
</pre>
<p>Users of VBA in Excel should note that the equivalent colour indices are in the range 1..56 instead of 8..63.</p>
<p>If the default palette does not provide a required colour you can override one of the built-in values. This is achieved by using the &quot;set_custom_color()&quot; workbook method to adjust the RGB (red green blue) components of the colour:</p>

<pre>    my $ferrari = $workbook-&gt;set_custom_color(40, 216, 12, 12);
    my $format  = $workbook-&gt;add_format(
                                        bg_color =&gt; $ferrari,
                                        pattern  =&gt; 1,
                                        border   =&gt; 1
                                      );
    $worksheet-&gt;write_blank('A1', $format);
</pre>
<p>The default Excel colour palette is shown in &quot;palette.html&quot; in the &quot;docs&quot; directory of the distro. You can generate an Excel version of the palette using &quot;colors.pl&quot; in the &quot;examples&quot; directory.</p> <h2>DATES AND TIME IN EXCEL</h2>
<p>There are two important things to understand about dates and times in Excel:</p>
<dl> 
<dt>1 A date/time in Excel is a real number plus an Excel number format.</dt> 
 
<dt>2 Spreadsheet::WriteExcel doesn't automatically convert date/time strings in &quot;write()&quot; to an Excel date/time.</dt> 

</dl>
<p>These two points are explained in more detail below along with some suggestions on how to convert times and dates to the required format.</p> <h3>An Excel date/time is a number plus a format</h3>
<p>If you write a date string with &quot;write()&quot; then all you will get is a string:</p>

<pre>    $worksheet-&gt;write('A1', '02/03/04'); # !! Writes a string not a date. !!
</pre>
<p>Dates and times in Excel are represented by real numbers, for example &quot;Jan 1 2001 12:30 AM&quot; is represented by the number 36892.521.</p>
<p>The integer part of the number stores the number of days since the epoch and the fractional part stores the percentage of the day.</p>
<p>A date or time in Excel is just like any other number. To have the number display as a date you must apply an Excel number format to it. Here are some examples.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('date_examples.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    $worksheet-&gt;set_column('A:A', 30); # For extra visibility.
    my $number    = 39506.5;
    $worksheet-&gt;write('A1', $number);            #     39506.5
    my $format2 = $workbook-&gt;add_format(num_format =&gt; 'dd/mm/yy');
    $worksheet-&gt;write('A2', $number , $format2); #     28/02/08
    my $format3 = $workbook-&gt;add_format(num_format =&gt; 'mm/dd/yy');
    $worksheet-&gt;write('A3', $number , $format3); #     02/28/08
    my $format4 = $workbook-&gt;add_format(num_format =&gt; 'd-m-yyyy');
    $worksheet-&gt;write('A4', $number , $format4); #     28-2-2008
    my $format5 = $workbook-&gt;add_format(num_format =&gt; 'dd/mm/yy hh:mm');
    $worksheet-&gt;write('A5', $number , $format5); #     28/02/08 12:00
    my $format6 = $workbook-&gt;add_format(num_format =&gt; 'd mmm yyyy');
    $worksheet-&gt;write('A6', $number , $format6); #     28 Feb 2008
    my $format7 = $workbook-&gt;add_format(num_format =&gt; 'mmm d yyyy hh:mm AM/PM');
    $worksheet-&gt;write('A7', $number , $format7); #     Feb 28 2008 12:00 PM
</pre> <h3>Spreadsheet::WriteExcel doesn't automatically convert date/time strings</h3>
<p>Spreadsheet::WriteExcel doesn't automatically convert input date strings into Excel's formatted date numbers due to the large number of possible date formats and also due to the possibility of misinterpretation.</p>
<p>For example, does &quot;02/03/04&quot; mean March 2 2004, February 3 2004 or even March 4 2002.</p>
<p>Therefore, in order to handle dates you will have to convert them to numbers and apply an Excel format. Some methods for converting dates are listed in the next section.</p>
<p>The most direct way is to convert your dates to the ISO8601 &quot;yyyy-mm-ddThh:mm:ss.sss&quot; date format and use the &quot;write_date_time()&quot; worksheet method:</p>

<pre>    $worksheet-&gt;write_date_time('A2', '2001-01-01T12:20', $format);
</pre>
<p>See the &quot;write_date_time()&quot; section of the documentation for more details.</p>
<p>A general methodology for handling date strings with &quot;write_date_time()&quot; is:</p>

<pre>    1. Identify incoming date/time strings with a regex.
    2. Extract the component parts of the date/time using the same regex.
    3. Convert the date/time to the ISO8601 format.
    4. Write the date/time using write_date_time() and a number format.
</pre>
<p>Here is an example:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    my $workbook    = Spreadsheet::WriteExcel-&gt;new('example.xls');
    my $worksheet   = $workbook-&gt;add_worksheet();
    # Set the default format for dates.
    my $date_format = $workbook-&gt;add_format(num_format =&gt; 'mmm d yyyy');
    # Increase column width to improve visibility of data.
    $worksheet-&gt;set_column('A:C', 20);
    # Simulate reading from a data source.
    my $row = 0;
    while (&lt;DATA&gt;) {
        chomp;
        my $col  = 0;
        my @data = split ' ';
        for my $item (@data) {
            # Match dates in the following formats: d/m/yy, d/m/yyyy
            if ($item =~ qr[^(\d{1,2})/(\d{1,2})/(\d{4})$]) {
                # Change to the date format required by write_date_time().
                my $date = sprintf &quot;%4d-%02d-%02dT&quot;, $3, $2, $1;
                $worksheet-&gt;write_date_time($row, $col++, $date, $date_format);
            }
            else {
                # Just plain data
                $worksheet-&gt;write($row, $col++, $item);
            }
        }
        $row++;
    }
    __DATA__
    Item    Cost    Date
    Book    10      1/9/2007
    Beer    4       12/9/2007
    Bed     500     5/10/2007
</pre>
<p>For a slightly more advanced solution you can modify the &quot;write()&quot; method to handle date formats of your choice via the &quot;add_write_handler()&quot; method. See the &quot;add_write_handler()&quot; section of the docs and the write_handler3.pl and write_handler4.pl programs in the examples directory of the distro.</p> <h3>Converting dates and times to an Excel date or time</h3>
<p>The &quot;write_date_time()&quot; method above is just one way of handling dates and times.</p>
<p>The Spreadsheet::WriteExcel::Utility module which is included in the distro has date/time handling functions:</p>

<pre>    use Spreadsheet::WriteExcel::Utility;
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
<p>Grouping in &quot;Spreadsheet::WriteExcel&quot; is achieved by setting the outline level via the &quot;set_row()&quot; and &quot;set_column()&quot; worksheet methods:</p>

<pre>    set_row($row, $height, $format, $hidden, $level, $collapsed)
    set_column($first_col, $last_col, $width, $format, $hidden, $level, $collapsed)
</pre>
<p>The following example sets an outline level of 1 for rows 1 and 2 (zero-indexed) and columns B to G. The parameters $height and $XF are assigned default values since they are undefined:</p>

<pre>    $worksheet-&gt;set_row(1, undef, undef, 0, 1);
    $worksheet-&gt;set_row(2, undef, undef, 0, 1);
    $worksheet-&gt;set_column('B:G', undef, undef, 0, 1);
</pre>
<p>Excel allows up to 7 outline levels. Therefore the $level parameter should be in the range &quot;0 &lt;= $level &lt;= 7&quot;.</p>
<p>Rows and columns can be collapsed by setting the $hidden flag for the hidden rows/columns and setting the $collapsed flag for the row/column that has the collapsed &quot;+&quot; symbol:</p>

<pre>    $worksheet-&gt;set_row(1, undef, undef, 1, 1);
    $worksheet-&gt;set_row(2, undef, undef, 1, 1);
    $worksheet-&gt;set_row(3, undef, undef, 0, 0, 1);        # Collapsed flag.
    $worksheet-&gt;set_column('B:G', undef, undef, 1, 1);
    $worksheet-&gt;set_column('H:H', undef, undef, 0, 0, 1); # Collapsed flag.
</pre>
<p>Note: Setting the $collapsed flag is particularly important for compatibility with OpenOffice.org and Gnumeric.</p>
<p>For a more complete example see the &quot;outline.pl&quot; and &quot;outline_collapsed.pl&quot; programs in the examples directory of the distro.</p>
<p>Some additional outline properties can be set via the &quot;outline_settings()&quot; worksheet method, see above.</p> <h2>DATA VALIDATION IN EXCEL</h2>
<p>Data validation is a feature of Excel which allows you to restrict the data that a users enters in a cell and to display help and warning messages. It also allows you to restrict input to values in a drop down list.</p>
<p>A typical use case might be to restrict data in a cell to integer values in a certain range, to provide a help message to indicate the required value and to issue a warning if the input data doesn't meet the stated criteria. In Spreadsheet::WriteExcel we could do that as follows:</p>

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
<p>The above example would look like this in Excel: &lt;http://homepage.eircom.net/~jmcnamara/perl/data_validation.jpg&gt;.</p>
<p>For more information on data validation see the following Microsoft support article &quot;Description and examples of data validation in Excel&quot;: &lt;http://support.microsoft.com/kb/211485&gt;.</p>
<p>The following sections describe how to use the &quot;data_validation()&quot; method and its various options.</p> <h3>data_validation($row, $col, { parameter =&gt; 'value', ... })</h3>
<p>The &quot;data_validation()&quot; method is used to construct an Excel data validation.</p>
<p>It can be applied to a single cell or a range of cells. You can pass 3 parameters such as &quot;($row, $col, {...})&quot; or 5 parameters such as &quot;($first_row, $first_col, $last_row, $last_col, {...})&quot;. You can also use &quot;A1&quot; style notation. For example:</p>

<pre>    $worksheet-&gt;data_validation(0, 0,       {...});
    $worksheet-&gt;data_validation(0, 0, 4, 1, {...});
    # Which are the same as:
    $worksheet-&gt;data_validation('A1',       {...});
    $worksheet-&gt;data_validation('A1:B5',    {...});
</pre>
<p>See also the note about &quot;Cell notation&quot; for more information.</p>
<p>The last parameter in &quot;data_validation()&quot; must be a hash ref containing the parameters that describe the type and style of the data validation. The allowable parameters are:</p>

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
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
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
<ul> <li><b>any</b> is used to specify that the type of data is unrestricted. This is the same as not applying a data validation. It is only provided for completeness and isn't used very often in the context of Spreadsheet::WriteExcel.</li> <li><b>integer</b> restricts the cell to integer values. Excel refers to this as 'whole number'.  <pre>    validate =&gt; 'integer',
    criteria =&gt; '&gt;',
    value    =&gt; 100,
    </pre> </li> <li><b>decimal</b> restricts the cell to decimal values.  <pre>    validate =&gt; 'decimal',
    criteria =&gt; '&gt;',
    value    =&gt; 38.6,
    </pre> </li> <li><b>list</b> restricts the cell to a set of user specified values. These can be passed in an array ref or as a cell range (named ranges aren't currently supported):  <pre>    validate =&gt; 'list',
    value    =&gt; ['open', 'high', 'close'],
    # Or like this:
    value    =&gt; 'B1:B3',
    </pre> <p>Excel requires that range references are only to cells on the same worksheet.</p> </li> <li><b>date</b> restricts the cell to date values. Dates in Excel are expressed as integer values but you can also pass an ISO860 style string as used in &quot;write_date_time()&quot;. See also &quot;DATES AND TIME IN EXCEL&quot; for more information about working with Excel's dates.  <pre>    validate =&gt; 'date',
    criteria =&gt; '&gt;',
    value    =&gt; 39653, # 24 July 2008
    # Or like this:
    value    =&gt; '2008-07-24T',
    </pre> </li> <li><b>time</b> restricts the cell to time values. Times in Excel are expressed as decimal values but you can also pass an ISO860 style string as used in &quot;write_date_time()&quot;. See also &quot;DATES AND TIME IN EXCEL&quot; for more information about working with Excel's times.  <pre>    validate =&gt; 'time',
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
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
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
<p>You can either use Excel's textual description strings, in the first column above, or the more common operator alternatives. The following are equivalent:</p>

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
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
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
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;maximum&quot; parameter is used to set the upper limiting value when the &quot;criteria&quot; is either 'between' or 'not between':</p>

<pre>    validate =&gt; 'integer',
    criteria =&gt; 'between',
    minimum  =&gt; 1,
    maximum  =&gt; 100,
</pre> <h3>ignore_blank</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;ignore_blank&quot; parameter is used to toggle on and off the 'Ignore blank' option in the Excel data validation dialog. When the option is on the data validation is not applied to blank data in the cell. It is on by default.</p>

<pre>    ignore_blank =&gt; 0,  # Turn the option off
</pre> <h3>dropdown</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;dropdown&quot; parameter is used to toggle on and off the 'In-cell dropdown' option in the Excel data validation dialog. When the option is on a dropdown list will be shown for &quot;list&quot; validations. It is on by default.</p>

<pre>    dropdown =&gt; 0,      # Turn the option off
</pre> <h3>input_title</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;input_title&quot; parameter is used to set the title of the input message that is displayed when a cell is entered. It has no default value and is only displayed if the input message is displayed. See the &quot;input_message&quot; parameter below.</p>

<pre>    input_title   =&gt; 'This is the input title',
</pre>
<p>The maximum title length is 32 characters. UTF8 strings are handled automatically in perl 5.8 and later.</p> <h3>input_message</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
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
<p>The maximum message length is 255 characters. UTF8 strings are handled automatically in perl 5.8 and later.</p> <h3>show_input</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;show_input&quot; parameter is used to toggle on and off the 'Show input message when cell is selected' option in the Excel data validation dialog. When the option is off an input message is not displayed even if it has been set using &quot;input_message&quot;. It is on by default.</p>

<pre>    show_input =&gt; 0,      # Turn the option off
</pre> <h3>error_title</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;error_title&quot; parameter is used to set the title of the error message that is displayed when the data validation criteria is not met. The default error title is 'Microsoft Excel'.</p>

<pre>    error_title   =&gt; 'Input value is not valid',
</pre>
<p>The maximum title length is 32 characters. UTF8 strings are handled automatically in perl 5.8 and later.</p> <h3>error_message</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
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
<p>The maximum message length is 255 characters. UTF8 strings are handled automatically in perl 5.8 and later.</p> <h3>error_type</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
<p>The &quot;error_type&quot; parameter is used to specify the type of error dialog that is displayed. There are 3 options:</p>

<pre>    'stop'
    'warning'
    'information'
</pre>
<p>The default is 'stop'.</p> <h3>show_error</h3>
<p>This parameter is passed in a hash ref to &quot;data_validation()&quot;.</p>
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
            source          =&gt; '=E4:G4',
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
<p>See also the &quot;data_validate.pl&quot; program in the examples directory of the distro.</p> <h2>ROW HEIGHTS AND WORKSHEET OBJECTS</h2>
<p>The following relates to worksheet objects such as images, comments and charts.</p>
<p>If you specify the height of a row that contains a worksheet object then Spreadsheet::WriteExcel will adjust the height of the object to maintain its default or user specified dimensions. In this way the object won't appear stretched or compressed in Excel.</p>
<p>However, Excel can also adjust the height of a row automatically if it contains cells that have the text wrap property set or contain large fonts. In these cases the height of the row is unknown to Spreadsheet::WriteExcel at execution time and the scaling calculations it performs are incorrect. The effect of this is that the object is stretched with the row when it is displayed in Excel.</p>
<p>In order to avoid this issue you should use the &quot;set_row()&quot; method to explicitly specify the height of any row that may otherwise be changed automatically by Excel.</p> <h2>FORMULAS AND FUNCTIONS IN EXCEL</h2> <h3>Caveats</h3>
<p>The first thing to note is that there are still some outstanding issues with the implementation of formulas and functions:</p>

<pre>    1. Writing a formula is much slower than writing the equivalent string.
    2. You cannot use array constants, i.e. {1;2;3}, in functions.
    3. Unary minus isn't supported.
    4. Whitespace is not preserved around operators.
    5. Named ranges are not supported.
    6. Array formulas are not supported.
</pre>
<p>However, these constraints will be removed in future versions. They are here because of a trade-off between features and time. Also, it is possible to work around issue 1 using the &quot;store_formula()&quot; and &quot;repeat_formula()&quot; methods as described later in this section.</p> <h3>Introduction</h3>
<p>The following is a brief introduction to formulas and functions in Excel and Spreadsheet::WriteExcel.</p>
<p>A formula is a string that begins with an equals sign:</p>

<pre>    '=A1+B1'
    '=AVERAGE(1, 2, 3)'
</pre>
<p>The formula can contain numbers, strings, boolean values, cell references, cell ranges and functions. Named ranges are not supported. Formulas should be written as they appear in Excel, that is cells and functions must be in uppercase.</p>
<p>Cells in Excel are referenced using the A1 notation system where the column is designated by a letter and the row by a number. Columns range from A to IV i.e. 0 to 255, rows range from 1 to 65536. The &quot;Spreadsheet::WriteExcel::Utility&quot; module that is included in the distro contains helper functions for dealing with A1 notation, for example:</p>

<pre>    use Spreadsheet::WriteExcel::Utility;
    ($row, $col) = xl_cell_to_rowcol('C2');  # (1, 2)
    $str         = xl_rowcol_to_cell(1, 2);  # C2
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
<p>The sheet reference and the cell reference are separated by &quot;!&quot; the exclamation mark symbol. If worksheet names contain spaces, commas or parentheses then Excel requires that the name is enclosed in single quotes as shown in the last two examples above. In order to avoid using a lot of escape characters you can use the quote operator &quot;q{}&quot; to protect the quotes. See &quot;perlop&quot; in the main Perl documentation. Only valid sheet names that have been added using the &quot;add_worksheet()&quot; method can be used in formulas. You cannot reference external workbooks.</p>
<p>The following table lists the operators that are available in Excel's formulas. The majority of the operators are the same as Perl's, differences are indicated:</p>

<pre>    Arithmetic operators:
    =====================
    Operator  Meaning                   Example
       +      Addition                  1+2
       -      Subtraction               2-1
       *      Multiplication            2*3
       /      Division                  1/4
       ^      Exponentiation            2^3      # Equivalent to **
       -      Unary minus               -(1+2)   # Not yet supported
       %      Percent (Not modulus)     13%      # Not supported, [1]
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
        &amp;     Concatenation             &quot;Hello &quot; &amp; &quot;World!&quot; # [2]
    Reference operators:
    ====================
    Operator  Meaning                   Example
        :     Range operator            A1:A4               # [3]
        ,     Union operator            SUM(1, 2+2, B3)     # [4]
    Notes:
    [1]: You can get a percentage with formatting and modulus with MOD().
    [2]: Equivalent to (&quot;Hello &quot; . &quot;World!&quot;) in Perl.
    [3]: This range is equivalent to cells A1, A2, A3 and A4.
    [4]: The comma behaves like the list separator in Perl.
</pre>
<p>The range and comma operators can have different symbols in non-English versions of Excel. These will be supported in a later version of Spreadsheet::WriteExcel. European users of Excel take note:</p>

<pre>    $worksheet-&gt;write('A1', '=SUM(1; 2; 3)'); # Wrong!!
    $worksheet-&gt;write('A1', '=SUM(1, 2, 3)'); # Okay
</pre>
<p>The following table lists all of the core functions supported by Excel 5 and Spreadsheet::WriteExcel. Any additional functions that are available through the &quot;Analysis ToolPak&quot; or other add-ins are not supported. These functions have all been tested to verify that they work.</p>

<pre>    ABS           DB            INDIRECT      NORMINV       SLN
    ACOS          DCOUNT        INFO          NORMSDIST     SLOPE
    ACOSH         DCOUNTA       INT           NORMSINV      SMALL
    ADDRESS       DDB           INTERCEPT     NOT           SQRT
    AND           DEGREES       IPMT          NOW           STANDARDIZE
    AREAS         DEVSQ         IRR           NPER          STDEV
    ASIN          DGET          ISBLANK       NPV           STDEVP
    ASINH         DMAX          ISERR         ODD           STEYX
    ATAN          DMIN          ISERROR       OFFSET        SUBSTITUTE
    ATAN2         DOLLAR        ISLOGICAL     OR            SUBTOTAL
    ATANH         DPRODUCT      ISNA          PEARSON       SUM
    AVEDEV        DSTDEV        ISNONTEXT     PERCENTILE    SUMIF
    AVERAGE       DSTDEVP       ISNUMBER      PERCENTRANK   SUMPRODUCT
    BETADIST      DSUM          ISREF         PERMUT        SUMSQ
    BETAINV       DVAR          ISTEXT        PI            SUMX2MY2
    BINOMDIST     DVARP         KURT          PMT           SUMX2PY2
    CALL          ERROR.TYPE    LARGE         POISSON       SUMXMY2
    CEILING       EVEN          LEFT          POWER         SYD
    CELL          EXACT         LEN           PPMT          T
    CHAR          EXP           LINEST        PROB          TAN
    CHIDIST       EXPONDIST     LN            PRODUCT       TANH
    CHIINV        FACT          LOG           PROPER        TDIST
    CHITEST       FALSE         LOG10         PV            TEXT
    CHOOSE        FDIST         LOGEST        QUARTILE      TIME
    CLEAN         FIND          LOGINV        RADIANS       TIMEVALUE
    CODE          FINV          LOGNORMDIST   RAND          TINV
    COLUMN        FISHER        LOOKUP        RANK          TODAY
    COLUMNS       FISHERINV     LOWER         RATE          TRANSPOSE
    COMBIN        FIXED         MATCH         REGISTER.ID   TREND
    CONCATENATE   FLOOR         MAX           REPLACE       TRIM
    CONFIDENCE    FORECAST      MDETERM       REPT          TRIMMEAN
    CORREL        FREQUENCY     MEDIAN        RIGHT         TRUE
    COS           FTEST         MID           ROMAN         TRUNC
    COSH          FV            MIN           ROUND         TTEST
    COUNT         GAMMADIST     MINUTE        ROUNDDOWN     TYPE
    COUNTA        GAMMAINV      MINVERSE      ROUNDUP       UPPER
    COUNTBLANK    GAMMALN       MIRR          ROW           VALUE
    COUNTIF       GEOMEAN       MMULT         ROWS          VAR
    COVAR         GROWTH        MOD           RSQ           VARP
    CRITBINOM     HARMEAN       MODE          SEARCH        VDB
    DATE          HLOOKUP       MONTH         SECOND        VLOOKUP
    DATEVALUE     HOUR          N             SIGN          WEEKDAY
    DAVERAGE      HYPGEOMDIST   NA            SIN           WEIBULL
    DAY           IF            NEGBINOMDIST  SINH          YEAR
    DAYS360       INDEX         NORMDIST      SKEW          ZTEST
</pre>
<p>You can also modify the module to support function names in the following languages: German, French, Spanish, Portuguese, Dutch, Finnish, Italian and Swedish. See the &quot;function_locale.pl&quot; program in the &quot;examples&quot; directory of the distro.</p>
<p>For a general introduction to Excel's formulas and an explanation of the syntax of the function refer to the Excel help files or the following: &lt;http://office.microsoft.com/en-us/assistance/CH062528031033.aspx&gt;.</p>
<p>If your formula doesn't work in Spreadsheet::WriteExcel try the following:</p>

<pre>    1. Verify that the formula works in Excel (or Gnumeric or OpenOffice.org).
    2. Ensure that it isn't on the Caveats list shown above.
    3. Ensure that cell references and formula names are in uppercase.
    4. Ensure that you are using ':' as the range operator, A1:A4.
    5. Ensure that you are using ',' as the union operator, SUM(1,2,3).
    6. Ensure that the function is in the above table.
</pre>
<p>If you go through steps 1-6 and you still have a problem, mail me.</p> <h3>Improving performance when working with formulas</h3>
<p>Writing a large number of formulas with Spreadsheet::WriteExcel can be slow. This is due to the fact that each formula has to be parsed and with the current implementation this is computationally expensive.</p>
<p>However, in a lot of cases the formulas that you write will be quite similar, for example:</p>

<pre>    $worksheet-&gt;write_formula('B1',    '=A1 * 3 + 50',    $format);
    $worksheet-&gt;write_formula('B2',    '=A2 * 3 + 50',    $format);
    ...
    ...
    $worksheet-&gt;write_formula('B99',   '=A999 * 3 + 50',  $format);
    $worksheet-&gt;write_formula('B1000', '=A1000 * 3 + 50', $format);
</pre>
<p>In this example the cell reference changes in iterations from &quot;A1&quot; to &quot;A1000&quot;. The parser treats this variable as a <i>token</i> and arranges it according to predefined rules. However, since the parser is oblivious to the value of the token, it is essentially performing the same calculation 1000 times. This is inefficient.</p>
<p>The way to avoid this inefficiency and thereby speed up the writing of formulas is to parse the formula once and then repeatedly substitute similar tokens.</p>
<p>A formula can be parsed and stored via the &quot;store_formula()&quot; worksheet method. You can then use the &quot;repeat_formula()&quot; method to substitute $pattern, $replace pairs in the stored formula:</p>

<pre>    my $formula = $worksheet-&gt;store_formula('=A1 * 3 + 50');
    for my $row (0..999) {
        $worksheet-&gt;repeat_formula($row, 1, $formula, $format, 'A1', 'A'.($row +1));
    }
</pre>
<p>On an arbitrary test machine this method was 10 times faster than the brute force method shown above.</p>
<p>For more information about how Spreadsheet::WriteExcel parses and stores formulas see the &quot;Spreadsheet::WriteExcel::Formula&quot; man page.</p>
<p>It should be noted however that the overall speed of direct formula parsing will be improved in a future version.</p> <h2>EXAMPLES</h2>
<p>See Spreadsheet::WriteExcel::Examples for a full list of examples.</p> <h3>Example 1</h3>
<p>The following example shows some of the basic features of Spreadsheet::WriteExcel.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    # Create a new workbook called simple.xls and add a worksheet
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('simple.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    # The general syntax is write($row, $column, $token). Note that row and
    # column are zero indexed
    # Write some text
    $worksheet-&gt;write(0, 0,  'Hi Excel!');
    # Write some numbers
    $worksheet-&gt;write(2, 0,  3);          # Writes 3
    $worksheet-&gt;write(3, 0,  3.00000);    # Writes 3
    $worksheet-&gt;write(4, 0,  3.00001);    # Writes 3.00001
    $worksheet-&gt;write(5, 0,  3.14159);    # TeX revision no.?
    # Write some formulas
    $worksheet-&gt;write(7, 0,  '=A3 + A6');
    $worksheet-&gt;write(8, 0,  '=IF(A5&gt;3,&quot;Yes&quot;, &quot;No&quot;)');
    # Write a hyperlink
    $worksheet-&gt;write(10, 0, 'http://www.perl.com/');
</pre> <h3>Example 2</h3>
<p>The following is a general example which demonstrates some features of working with multiple worksheets.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    # Create a new Excel workbook
    my $workbook = Spreadsheet::WriteExcel-&gt;new('regions.xls');
    # Add some worksheets
    my $north = $workbook-&gt;add_worksheet('North');
    my $south = $workbook-&gt;add_worksheet('South');
    my $east  = $workbook-&gt;add_worksheet('East');
    my $west  = $workbook-&gt;add_worksheet('West');
    # Add a Format
    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    $format-&gt;set_color('blue');
    # Add a caption to each worksheet
    foreach my $worksheet ($workbook-&gt;sheets()) {
        $worksheet-&gt;write(0, 0, 'Sales', $format);
    }
    # Write some data
    $north-&gt;write(0, 1, 200000);
    $south-&gt;write(0, 1, 100000);
    $east-&gt;write (0, 1, 150000);
    $west-&gt;write (0, 1, 100000);
    # Set the active worksheet
    $south-&gt;activate();
    # Set the width of the first column
    $south-&gt;set_column(0, 0, 20);
    # Set the active cell
    $south-&gt;set_selection(0, 1);
</pre> <h3>Example 3</h3>
<p>This example shows how to use a conditional numerical format with colours to indicate if a share price has gone up or down.</p>

<pre>    use strict;
    use Spreadsheet::WriteExcel;
    # Create a new workbook and add a worksheet
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('stocks.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    # Set the column width for columns 1, 2, 3 and 4
    $worksheet-&gt;set_column(0, 3, 15);
    # Create a format for the column headings
    my $header = $workbook-&gt;add_format();
    $header-&gt;set_bold();
    $header-&gt;set_size(12);
    $header-&gt;set_color('blue');
    # Create a format for the stock price
    my $f_price = $workbook-&gt;add_format();
    $f_price-&gt;set_align('left');
    $f_price-&gt;set_num_format('$0.00');
    # Create a format for the stock volume
    my $f_volume = $workbook-&gt;add_format();
    $f_volume-&gt;set_align('left');
    $f_volume-&gt;set_num_format('#,##0');
    # Create a format for the price change. This is an example of a
    # conditional format. The number is formatted as a percentage. If it is
    # positive it is formatted in green, if it is negative it is formatted
    # in red and if it is zero it is formatted as the default font colour
    # (in this case black). Note: the [Green] format produces an unappealing
    # lime green. Try [Color 10] instead for a dark green.
    #
    my $f_change = $workbook-&gt;add_format();
    $f_change-&gt;set_align('left');
    $f_change-&gt;set_num_format('[Green]0.0%;[Red]-0.0%;0.0%');
    # Write out the data
    $worksheet-&gt;write(0, 0, 'Company',$header);
    $worksheet-&gt;write(0, 1, 'Price',  $header);
    $worksheet-&gt;write(0, 2, 'Volume', $header);
    $worksheet-&gt;write(0, 3, 'Change', $header);
    $worksheet-&gt;write(1, 0, 'Damage Inc.'       );
    $worksheet-&gt;write(1, 1, 30.25,    $f_price ); # $30.25
    $worksheet-&gt;write(1, 2, 1234567,  $f_volume); # 1,234,567
    $worksheet-&gt;write(1, 3, 0.085,    $f_change); # 8.5% in green
    $worksheet-&gt;write(2, 0, 'Dump Corp.'        );
    $worksheet-&gt;write(2, 1, 1.56,     $f_price ); # $1.56
    $worksheet-&gt;write(2, 2, 7564,     $f_volume); # 7,564
    $worksheet-&gt;write(2, 3, -0.015,   $f_change); # -1.5% in red
    $worksheet-&gt;write(3, 0, 'Rev Ltd.'          );
    $worksheet-&gt;write(3, 1, 0.13,     $f_price ); # $0.13
    $worksheet-&gt;write(3, 2, 321,      $f_volume); # 321
    $worksheet-&gt;write(3, 3, 0,        $f_change); # 0 in the font color (black)
</pre> <h3>Example 4</h3>
<p>The following is a simple example of using functions.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    # Create a new workbook and add a worksheet
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('stats.xls');
    my $worksheet = $workbook-&gt;add_worksheet('Test data');
    # Set the column width for columns 1
    $worksheet-&gt;set_column(0, 0, 20);
    # Create a format for the headings
    my $format = $workbook-&gt;add_format();
    $format-&gt;set_bold();
    # Write the sample data
    $worksheet-&gt;write(0, 0, 'Sample', $format);
    $worksheet-&gt;write(0, 1, 1);
    $worksheet-&gt;write(0, 2, 2);
    $worksheet-&gt;write(0, 3, 3);
    $worksheet-&gt;write(0, 4, 4);
    $worksheet-&gt;write(0, 5, 5);
    $worksheet-&gt;write(0, 6, 6);
    $worksheet-&gt;write(0, 7, 7);
    $worksheet-&gt;write(0, 8, 8);
    $worksheet-&gt;write(1, 0, 'Length', $format);
    $worksheet-&gt;write(1, 1, 25.4);
    $worksheet-&gt;write(1, 2, 25.4);
    $worksheet-&gt;write(1, 3, 24.8);
    $worksheet-&gt;write(1, 4, 25.0);
    $worksheet-&gt;write(1, 5, 25.3);
    $worksheet-&gt;write(1, 6, 24.9);
    $worksheet-&gt;write(1, 7, 25.2);
    $worksheet-&gt;write(1, 8, 24.8);
    # Write some statistical functions
    $worksheet-&gt;write(4,  0, 'Count', $format);
    $worksheet-&gt;write(4,  1, '=COUNT(B1:I1)');
    $worksheet-&gt;write(5,  0, 'Sum', $format);
    $worksheet-&gt;write(5,  1, '=SUM(B2:I2)');
    $worksheet-&gt;write(6,  0, 'Average', $format);
    $worksheet-&gt;write(6,  1, '=AVERAGE(B2:I2)');
    $worksheet-&gt;write(7,  0, 'Min', $format);
    $worksheet-&gt;write(7,  1, '=MIN(B2:I2)');
    $worksheet-&gt;write(8,  0, 'Max', $format);
    $worksheet-&gt;write(8,  1, '=MAX(B2:I2)');
    $worksheet-&gt;write(9,  0, 'Standard Deviation', $format);
    $worksheet-&gt;write(9,  1, '=STDEV(B2:I2)');
    $worksheet-&gt;write(10, 0, 'Kurtosis', $format);
    $worksheet-&gt;write(10, 1, '=KURT(B2:I2)');
</pre> <h3>Example 5</h3>
<p>The following example converts a tab separated file called &quot;tab.txt&quot; into an Excel file called &quot;tab.xls&quot;.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::WriteExcel;
    open (TABFILE, 'tab.txt') or die &quot;tab.txt: $!&quot;;
    my $workbook  = Spreadsheet::WriteExcel-&gt;new('tab.xls');
    my $worksheet = $workbook-&gt;add_worksheet();
    # Row and column are zero indexed
    my $row = 0;
    while (&lt;TABFILE&gt;) {
        chomp;
        # Split on single tab
        my @Fld = split('\t', $_);
        my $col = 0;
        foreach my $token (@Fld) {
            $worksheet-&gt;write($row, $col, $token);
            $col++;
        }
        $row++;
    }
</pre>
<p>NOTE: This is a simple conversion program for illustrative purposes only. For converting a CSV or Tab separated or any other type of delimited text file to Excel I recommend the more rigorous csv2xls program that is part of H.Merijn Brand's Text::CSV_XS module distro.</p>
<p>See the examples/csv2xls link here: &lt;http://search.cpan.org/~hmbrand/Text-CSV_XS/MANIFEST&gt;.</p> <h3>Additional Examples</h3>
<p>The following is a description of the example files that are provided in the standard Spreadsheet::WriteExcel distribution. They demonstrate the different features and options of the module. See Spreadsheet::WriteExcel::Examples for more details.</p>

<pre>    Getting started
    ===============
    a_simple.pl             A get started example with some basic features.
    demo.pl                 A demo of some of the available features.
    regions.pl              A simple example of multiple worksheets.
    stats.pl                Basic formulas and functions.
    formats.pl              All the available formatting on several worksheets.
    bug_report.pl           A template for submitting bug reports.
    Advanced
    ========
    autofilter.pl           Examples of worksheet autofilters.
    autofit.pl              Simulate Excel's autofit for column widths.
    bigfile.pl              Write past the 7MB limit with OLE::Storage_Lite.
    cgi.pl                  A simple CGI program.
    chart_area.pl           A demo of area style charts.
    chart_bar.pl            A demo of bar (vertical histogram) style charts.
    chart_column.pl         A demo of column (histogram) style charts.
    chart_line.pl           A demo of line style charts.
    chart_pie.pl            A demo of pie style charts.
    chart_scatter.pl        A demo of scatter style charts.
    chart_stock.pl          A demo of stock style charts.
    chess.pl                An example of reusing formatting via properties.
    colors.pl               A demo of the colour palette and named colours.
    comments1.pl            Add comments to worksheet cells.
    comments2.pl            Add comments with advanced options.
    copyformat.pl           Example of copying a cell format.
    data_validate.pl        An example of data validation and dropdown lists.
    date_time.pl            Write dates and times with write_date_time().
    defined_name.pl         Example of how to create defined names.
    diag_border.pl          A simple example of diagonal cell borders.
    easter_egg.pl           Expose the Excel97 flight simulator.
    filehandle.pl           Examples of working with filehandles.
    formula_result.pl       Formulas with user specified results.
    headers.pl              Examples of worksheet headers and footers.
    hide_sheet.pl           Simple example of hiding a worksheet.
    hyperlink1.pl           Shows how to create web hyperlinks.
    hyperlink2.pl           Examples of internal and external hyperlinks.
    images.pl               Adding images to worksheets.
    indent.pl               An example of cell indentation.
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
    panes.pl                An examples of how to create panes.
    properties.pl           Add document properties to a workbook.
    protection.pl           Example of cell locking and formula hiding.
    repeat.pl               Example of writing repeated formulas.
    right_to_left.pl        Change default sheet direction to right to left.
    row_wrap.pl             How to wrap data from one worksheet onto another.
    sales.pl                An example of a simple sales spreadsheet.
    sendmail.pl             Send an Excel email attachment using Mail::Sender.
    stats_ext.pl            Same as stats.pl with external references.
    stocks.pl               Demonstrates conditional formatting.
    tab_colors.pl           Example of how to set worksheet tab colours.
    textwrap.pl             Demonstrates text wrapping options.
    win32ole.pl             A sample Win32::OLE example for comparison.
    write_arrays.pl         Example of writing 1D or 2D arrays of data.
    write_handler1.pl       Example of extending the write() method. Step 1.
    write_handler2.pl       Example of extending the write() method. Step 2.
    write_handler3.pl       Example of extending the write() method. Step 3.
    write_handler4.pl       Example of extending the write() method. Step 4.
    write_to_scalar.pl      Example of writing an Excel file to a Perl scalar.
    Unicode
    =======
    unicode_utf16.pl        Simple example of using Unicode UTF16 strings.
    unicode_utf16_japan.pl  Write Japanese Unicode strings using UTF-16.
    unicode_cyrillic.pl     Write Russian Cyrillic strings using UTF-8.
    unicode_list.pl         List the chars in a Unicode font.
    unicode_2022_jp.pl      Japanese: ISO-2022-JP to utf8 in perl 5.8.
    unicode_8859_11.pl      Thai:     ISO-8859_11 to utf8 in perl 5.8.
    unicode_8859_7.pl       Greek:    ISO-8859_7  to utf8 in perl 5.8.
    unicode_big5.pl         Chinese:  BIG5        to utf8 in perl 5.8.
    unicode_cp1251.pl       Russian:  CP1251      to utf8 in perl 5.8.
    unicode_cp1256.pl       Arabic:   CP1256      to utf8 in perl 5.8.
    unicode_koi8r.pl        Russian:  KOI8-R      to utf8 in perl 5.8.
    unicode_polish_utf8.pl  Polish :  UTF8        to utf8 in perl 5.8.
    unicode_shift_jis.pl    Japanese: Shift JIS   to utf8 in perl 5.8.
    Utility
    =======
    csv2xls.pl              Program to convert a CSV file to an Excel file.
    tab2xls.pl              Program to convert a tab separated file to xls.
    datecalc1.pl            Convert Unix/Perl time to Excel time.
    datecalc2.pl            Calculate an Excel date using Date::Calc.
    lecxe.pl                Convert Excel to WriteExcel using Win32::OLE.
    Developer
    =========
    convertA1.pl            Helper functions for dealing with A1 notation.
    function_locale.pl      Add non-English function names to Formula.pm.
    writeA1.pl              Example of how to extend the module.
</pre> <h2>LIMITATIONS</h2>
<p>The following limits are imposed by Excel:</p>

<pre>    Description                          Limit
    -----------------------------------  ------
    Maximum number of chars in a string  32767
    Maximum number of columns            256
    Maximum number of rows               65536
    Maximum chars in a sheet name        31
    Maximum chars in a header/footer     254
</pre>
<p>For Excel 2007+ file limits see the Excel::Writer::XLSX module.</p>
<p>The minimum file size is 6K due to the OLE overhead. The maximum file size is approximately 7MB (7087104 bytes) of BIFF data. This can be extended by installing Takanori Kawai's OLE::Storage_Lite module &lt;http://search.cpan.org/search?dist=OLE-Storage_Lite&gt; see the &quot;bigfile.pl&quot; example in the &quot;examples&quot; directory of the distro.</p> <h2>DOWNLOADING</h2>
<p>The latest version of this module is always available at: &lt;http://search.cpan.org/search?dist=Spreadsheet-WriteExcel/&gt;.</p> <h2>REQUIREMENTS</h2>
<p>This module requires Perl &gt;= 5.005, Parse::RecDescent, File::Temp and OLE::Storage_Lite:</p>

<pre>    http://search.cpan.org/search?dist=Parse-RecDescent/ # For formulas.
    http://search.cpan.org/search?dist=File-Temp/        # For set_tempdir().
    http://search.cpan.org/search?dist=OLE-Storage_Lite/ # For files &gt; 7MB.
</pre>
<p>Note, these aren't strict requirements. Spreadsheet::WriteExcel will work without these modules if you don't use <b>write_formula()</b>, <b>set_tempdir()</b> or create files greater than 7MB. However, it is best to install them if possible and they will be installed automatically if you use a tool such as CPAN.pm or ppm.</p> <h2>INSTALLATION</h2>
<p>See the INSTALL or install.html docs that come with the distribution or: &lt;http://search.cpan.org/src/JMCNAMARA/Spreadsheet-WriteExcel-2.31/INSTALL&gt;.</p> <h2>PORTABILITY</h2>
<p>Spreadsheet::WriteExcel will work on the majority of Windows, UNIX and Macintosh platforms. Specifically, the module will work on any system where perl packs floats in the 64 bit IEEE format. The float must also be in little-endian format but it will be reversed if necessary. Thus:</p>

<pre>    print join(' ', map { sprintf '%#02x', $_ } unpack('C*', pack 'd', 1.2345)), &quot;\n&quot;;
</pre>
<p>should give (or in reverse order):</p>

<pre>    0x8d 0x97 0x6e 0x12 0x83 0xc0 0xf3 0x3f
</pre>
<p>In general, if you don't know whether your system supports a 64 bit IEEE float or not, it probably does. If your system doesn't, WriteExcel will &quot;croak()&quot; with the message given in the &quot;DIAGNOSTICS&quot; section. You can check which platforms the module has been tested on at the CPAN testers site: &lt;http://testers.cpan.org/search?request=dist&amp;dist=Spreadsheet-WriteExcel&gt;.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Filename required by Spreadsheet::WriteExcel-&gt;<b>new()</b></dt> 
<dd>A filename must be given in the constructor.</dd> 
<dt>Can't open filename. It may be in use or protected.</dt> 
<dd>The file cannot be opened for writing. The directory that you are writing to may be protected or the file may be in use by another program.</dd> 
<dt>Unable to create tmp files via <b>File::Temp::tempfile()</b>...</dt> 
<dd>This is a &quot;-w&quot; warning. You will see it if you are using Spreadsheet::WriteExcel in an environment where temporary files cannot be created, in which case all data will be stored in memory. The warning is for information only: it does not affect creation but it will affect the speed of execution for large files. See the &quot;set_tempdir&quot; workbook method.</dd> 
<dt>Maximum file size, 7087104, exceeded.</dt> 
<dd>The current OLE implementation only supports a maximum BIFF file of this size. This limit can be extended, see the &quot;LIMITATIONS&quot; section.</dd> 
<dt>Can't locate Parse/RecDescent.pm in @INC ...</dt> 
<dd>Spreadsheet::WriteExcel requires the Parse::RecDescent module. Download it from CPAN: &lt;http://search.cpan.org/search?dist=Parse-RecDescent&gt;</dd> 
<dt>Couldn't parse formula ...</dt> 
<dd>There are a large number of warnings which relate to badly formed formulas and functions. See the &quot;FORMULAS AND FUNCTIONS IN EXCEL&quot; section for suggestions on how to avoid these errors. You should also check the formula in Excel to ensure that it is valid.</dd> 
<dt>Required floating point format not supported on this platform.</dt> 
<dd>Operating system doesn't support 64 bit IEEE float or it is byte-ordered in a way unknown to WriteExcel.</dd> 
<dt>'file.xls' cannot be accessed. The file may be read-only ...</dt> 
<dd>You may sometimes encounter the following error when trying to open a file in Excel: &quot;file.xls cannot be accessed. The file may be read-only, or you may be trying to access a read-only location. Or, the server the document is stored on may not be responding.&quot; <p>This error generally means that the Excel file has been corrupted. There are two likely causes of this: the file was FTPed in ASCII mode instead of binary mode or else the file was created with &quot;UTF-8&quot; data returned by an XML parser. See &quot;Warning about XML::Parser and perl 5.6&quot; for further details.</p> </dd>
</dl> <h2>THE EXCEL BINARY FORMAT</h2>
<p>The following is some general information about the Excel binary format for anyone who may be interested.</p>
<p>Excel data is stored in the &quot;Binary Interchange File Format&quot; (BIFF) file format. Details of this format are given in &quot;Excel 97-2007 Binary File Format Specification&quot; &lt;http://www.microsoft.com/interop/docs/OfficeBinaryFormats.mspx&gt;.</p>
<p>Daniel Rentz of OpenOffice.org has also written a detailed description of the Excel workbook records, see &lt;http://sc.openoffice.org/excelfileformat.pdf&gt;.</p>
<p>Charles Wybble has collected together additional information about the Excel file format. See &quot;The Chicago Project&quot; at &lt;http://chicago.sourceforge.net/devel/&gt;.</p>
<p>The BIFF data is stored along with other data in an OLE Compound File. This is a structured storage which acts like a file system within a file. A Compound File is comprised of storages and streams which, to follow the file system analogy, are like directories and files.</p>
<p>The OLE format is explained in the &quot;Windows Compound Binary File Format Specification&quot; &lt;http://www.microsoft.com/interop/docs/supportingtechnologies.mspx&gt;</p>
<p>The Digital Imaging Group have also detailed the OLE format in the JPEG2000 specification: see Appendix A of &lt;http://www.i3a.org/pdf/wg1n1017.pdf&gt;.</p>
<p>Please note that the provision of this information does not constitute an invitation to start hacking at the BIFF or OLE file formats. There are more interesting ways to waste your time. ;-)</p> <h2>WRITING EXCEL FILES</h2>
<p>Depending on your requirements, background and general sensibilities you may prefer one of the following methods of getting data into Excel:</p>
<ul> <li>Win32::OLE module and office automation <p>This requires a Windows platform and an installed copy of Excel. This is the most powerful and complete method for interfacing with Excel. See &lt;http://www.activestate.com/ASPN/Reference/Products/ActivePerl-5.6/faq/Windows/ActivePerl-Winfaq12.html&gt; and &lt;http://www.activestate.com/ASPN/Reference/Products/ActivePerl-5.6/site/lib/Win32/OLE.html&gt;. If your main platform is UNIX but you have the resources to set up a separate Win32/MSOffice server, you can convert office documents to text, postscript or PDF using Win32::OLE. For a demonstration of how to do this using Perl see Docserver: &lt;http://search.cpan.org/search?mode=module&amp;query=docserver&gt;.</p> </li> <li>CSV, comma separated variables or text <p>If the file extension is &quot;csv&quot;, Excel will open and convert this format automatically. Generating a valid CSV file isn't as easy as it seems. Have a look at the DBD::RAM, DBD::CSV, Text::xSV and Text::CSV_XS modules.</p> </li> <li>DBI with DBD::ADO or DBD::ODBC <p>Excel files contain an internal index table that allows them to act like a database file. Using one of the standard Perl database modules you can connect to an Excel file as a database.</p> </li> <li>DBD::Excel <p>You can also access Spreadsheet::WriteExcel using the standard DBI interface via Takanori Kawai's DBD::Excel module &lt;http://search.cpan.org/dist/DBD-Excel&gt;</p> </li> <li>Spreadsheet::WriteExcelXML <p>This module allows you to create an Excel XML file using the same interface as Spreadsheet::WriteExcel. See: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcelXML&gt;</p> </li> <li>Excel::Template <p>This module allows you to create an Excel file from an XML template in a manner similar to HTML::Template. See &lt;http://search.cpan.org/dist/Excel-Template/&gt;.</p> </li> <li>Spreadsheet::WriteExcel::FromXML <p>This module allows you to turn a simple XML file into an Excel file using Spreadsheet::WriteExcel as a back-end. The format of the XML file is defined by a supplied DTD: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel-FromXML&gt;.</p> </li> <li>Spreadsheet::WriteExcel::Simple <p>This provides an easier interface to Spreadsheet::WriteExcel: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel-Simple&gt;.</p> </li> <li>Spreadsheet::WriteExcel::FromDB <p>This is a useful module for creating Excel files directly from a DB table: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel-FromDB&gt;.</p> </li> <li>HTML tables <p>This is an easy way of adding formatting via a text based format.</p> </li> <li>XML or HTML <p>The Excel XML and HTML file specification are available from &lt;http://msdn.microsoft.com/library/officedev/ofxml2k/ofxml2k.htm&gt;.</p> </li>
</ul>
<p>For other Perl-Excel modules try the following search: &lt;http://search.cpan.org/search?mode=module&amp;query=excel&gt;.</p> <h2>READING EXCEL FILES</h2>
<p>To read data from Excel files try:</p>
<ul> <li>Spreadsheet::ParseExcel <p>This uses the OLE::Storage-Lite module to extract data from an Excel file. &lt;http://search.cpan.org/dist/Spreadsheet-ParseExcel&gt;.</p> </li> <li>Spreadsheet::ParseExcel_XLHTML <p>This module uses Spreadsheet::ParseExcel's interface but uses xlHtml (see below) to do the conversion: &lt;http://search.cpan.org/dist/Spreadsheet-ParseExcel_XLHTML&gt; Spreadsheet::ParseExcel_XLHTML</p> </li> <li>xlHtml <p>This is an open source &quot;Excel to HTML Converter&quot; C/C++ project at &lt;http://chicago.sourceforge.net/xlhtml/&gt;.</p> </li> <li>DBD::Excel (reading) <p>You can also access Spreadsheet::ParseExcel using the standard DBI interface via Takanori Kawai's DBD::Excel module &lt;http://search.cpan.org/dist/DBD-Excel&gt;.</p> </li> <li>Win32::OLE module and office automation (reading) <p>See, the section &quot;WRITING EXCEL FILES&quot;.</p> </li> <li>HTML tables (reading) <p>If the files are saved from Excel in a HTML format the data can be accessed using HTML::TableExtract &lt;http://search.cpan.org/dist/HTML-TableExtract&gt;.</p> </li> <li>DBI with DBD::ADO or DBD::ODBC. <p>See, the section &quot;WRITING EXCEL FILES&quot;.</p> </li> <li>XML::Excel <p>Converts Excel files to XML using Spreadsheet::ParseExcel &lt;http://search.cpan.org/dist/XML-Excel&gt;.</p> </li> <li>OLE::Storage, aka LAOLA <p>This is a Perl interface to OLE file formats. In particular, the distro contains an Excel to HTML converter called Herbert, &lt;http://user.cs.tu-berlin.de/~schwartz/pmh/&gt;. This has been superseded by the Spreadsheet::ParseExcel module.</p> </li>
</ul>
<p>For other Perl-Excel modules try the following search: &lt;http://search.cpan.org/search?mode=module&amp;query=excel&gt;.</p>
<p>If you wish to view Excel files on a UNIX/Linux platform check out the excellent Gnumeric spreadsheet application at &lt;http://www.gnome.org/projects/gnumeric/&gt; or OpenOffice.org at &lt;http://www.openoffice.org/&gt;.</p>
<p>If you wish to view Excel files on a Windows platform which doesn't have Excel installed you can use the free Microsoft Excel Viewer &lt;http://office.microsoft.com/downloads/2000/xlviewer.aspx&gt;.</p> <h2>MODIFYING AND REWRITING EXCEL FILES</h2>
<p>An Excel file is a binary file within a binary file. It contains several interlinked checksums and changing even one byte can cause it to become corrupted.</p>
<p>As such you cannot simply append or update an Excel file. The only way to achieve this is to read the entire file into memory, make the required changes or additions and then write the file out again.</p>
<p>You can read and rewrite an Excel file using the Spreadsheet::ParseExcel::SaveParser module which is a wrapper around Spreadsheet::ParseExcel and Spreadsheet::WriteExcel. It is part of the Spreadsheet::ParseExcel package: &lt;http://search.cpan.org/search?dist=Spreadsheet-ParseExcel&gt;.</p>
<p>However, you can only rewrite the features that Spreadsheet::WriteExcel supports so macros, graphs and some other features in the original Excel file will be lost. Also, formulas aren't rewritten, only the result of a formula is written.</p>
<p>Here is an example:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::ParseExcel;
    use Spreadsheet::ParseExcel::SaveParser;
    # Open the template with SaveParser
    my $parser   = new Spreadsheet::ParseExcel::SaveParser;
    my $template = $parser-&gt;Parse('template.xls');
    my $sheet    = 0;
    my $row      = 0;
    my $col      = 0;
    # Get the format from the cell
    my $format   = $template-&gt;{Worksheet}[$sheet]
                            -&gt;{Cells}[$row][$col]
                            -&gt;{FormatNo};
    # Write data to some cells
    $template-&gt;AddCell(0, $row,   $col,   1,     $format);
    $template-&gt;AddCell(0, $row+1, $col, &quot;Hello&quot;, $format);
    # Add a new worksheet
    $template-&gt;AddWorksheet('New Data');
    # The SaveParser SaveAs() method returns a reference to a
    # Spreadsheet::WriteExcel object. If you wish you can then
    # use this to access any of the methods that aren't
    # available from the SaveParser object. If you don't need
    # to do this just use SaveAs().
    #
    my $workbook;
    {
        # SaveAs generates a lot of harmless warnings about unset
        # Worksheet properties. You can ignore them if you wish.
        local $^W = 0;
        # Rewrite the file or save as a new file
        $workbook = $template-&gt;SaveAs('new.xls');
    }
    # Use Spreadsheet::WriteExcel methods
    my $worksheet  = $workbook-&gt;sheets(0);
    $worksheet-&gt;write($row+2, $col, &quot;World2&quot;);
    $workbook-&gt;close();
</pre> <h2>Warning about XML::Parser and perl 5.6</h2>
<p>You must be careful when using Spreadsheet::WriteExcel in conjunction with perl 5.6 and XML::Parser (and other XML parsers) due to the fact that the data returned by the parser is generally in &quot;UTF-8&quot; format.</p>
<p>When &quot;UTF-8&quot; strings are added to Spreadsheet::WriteExcel's internal data it causes the generated Excel file to become corrupt.</p>
<p>Note, this doesn't affect perl 5.005 (which doesn't try to handle &quot;UTF-8&quot;) or 5.8 (which handles it correctly).</p>
<p>To avoid this problem you should upgrade to perl 5.8, if possible, or else you should convert the output data from XML::Parser to ASCII or ISO-8859-1 using one of the following methods:</p>

<pre>    $new_str = pack 'C*', unpack 'U*', $utf8_str;
    use Unicode::MapUTF8 'from_utf8';
    $new_str = from_utf8({-str =&gt; $utf8_str, -charset =&gt; 'ISO-8859-1'});
</pre> <h2>Warning about Office Service Pack 3</h2>
<p>If you have Office Service Pack 3 (SP3) installed you may see the following warning when you open a file created by Spreadsheet::WriteExcel:</p>

<pre>    &quot;File Error: data may have been lost&quot;.
</pre>
<p>This is usually caused by multiple instances of data in a cell.</p>
<p>SP3 changed Excel's default behaviour when it encounters multiple data in a cell so that it issues a warning when the file is opened and it displays the first data that was written. Prior to SP3 it didn't issue a warning and displayed the last data written.</p>
<p>For a longer discussion and some workarounds see the following: &lt;http://groups.google.com/group/spreadsheet-writeexcel/browse_thread/thread/3dcea40e6620af3a&gt;.</p> <h2>BUGS</h2>
<p>Formulas are formulae.</p>
<p>XML and &quot;UTF-8&quot; data on perl 5.6 can cause Excel files created by Spreadsheet::WriteExcel to become corrupt. See &quot;Warning about XML::Parser and perl 5.6&quot; for further details.</p>
<p>The format object that is used with a &quot;merge_range()&quot; method call is marked internally as being associated with a merged range. It is a fatal error to use a merged format in a non-merged cell. The current workaround is to use separate formats for merged and non-merged cell. This restriction will be removed in a future release.</p>
<p>Nested formulas sometimes aren't parsed correctly and give a result of &quot;#VALUE&quot;. If you come across a formula that parses like this, let me know.</p>
<p>Spreadsheet::ParseExcel: All formulas created by Spreadsheet::WriteExcel are read as having a value of zero. This is because Spreadsheet::WriteExcel only stores the formula and not the calculated result.</p>
<p>OpenOffice.org: No known issues in this release.</p>
<p>Gnumeric: No known issues in this release.</p>
<p>If you wish to submit a bug report run the &quot;bug_report.pl&quot; program in the &quot;examples&quot; directory of the distro.</p> <h2>Migrating to Excel::Writer::XLSX</h2>
<p>Spreadsheet::WriteExcel is in maintenance only mode and has effectively been superseded by Excel::Writer::XLSX.</p>
<p>Excel::Writer::XLSX is an API compatible, drop-in replacement for Spreadsheet::WriteExcel. It also has many more features such as conditional formats, better charts, better formula handling, Excel tables and even sparklines.</p>
<p>To convert your Spreadsheet::WriteExcel program to Excel::Writer::XLSX you only need do the following:</p>
<ul> <li>Substitute Excel::Writer::XLSX for Spreadsheet::WriteExcel in your program.</li> <li>Change the file extension of the output file from &quot;.xls&quot; to &quot;.xlsx&quot;.</li> <li>Optionally replace &quot;store_formula()&quot; and &quot;repeat_formula()&quot; with &quot;write_formula()&quot; which is no longer an expensive operation in Excel::Writer::XLSX. However, you can leave them unchanged if required.</li>
</ul>
<p>There are some differences between the formats and the modules that are worth noting:</p>
<ul> <li>The default font in the XLSX format is Calibri 11 not Arial 10.</li> <li>Default column widths and row heights are different between XLS and XLSX.</li> <li>The Excel::Writer::XLSX module uses more memory by default but has a optimisation mode to reduce usage for large files.</li> <li>The XLSX format doesn't have reading support that is as complete as Spreadsheet::ParseExcel.</li>
</ul> <h2>REPOSITORY</h2>
<p>The Spreadsheet::WriteExcel source code in host on github: &lt;http://github.com/jmcnamara/spreadsheet-writeexcel&gt;.</p> <h2>MAILING LIST</h2>
<p>There is a Google group for discussing and asking questions about Spreadsheet::WriteExcel. This is a good place to search to see if your question has been asked before: &lt;http://groups.google.com/group/spreadsheet-writeexcel&gt;.</p>
<p>Alternatively you can keep up to date with future releases by subscribing at: &lt;http://freshmeat.net/projects/writeexcel/&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd care to donate to the Spreadsheet::WriteExcel project, you can do so via PayPal: &lt;http://tinyurl.com/7ayes&gt;.</p> <h2>SEE ALSO</h2>
<p>Spreadsheet::ParseExcel: &lt;http://search.cpan.org/dist/Spreadsheet-ParseExcel&gt;.</p>
<p>Spreadsheet-WriteExcel-FromXML: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel-FromXML&gt;.</p>
<p>Spreadsheet::WriteExcel::FromDB: &lt;http://search.cpan.org/dist/Spreadsheet-WriteExcel-FromDB&gt;.</p>
<p>Excel::Template: &lt;http://search.cpan.org/~rkinyon/Excel-Template/&gt;.</p>
<p>DateTime::Format::Excel: &lt;http://search.cpan.org/dist/DateTime-Format-Excel&gt;.</p>
<p>&quot;Reading and writing Excel files with Perl&quot; by Teodor Zlatanov, at IBM developerWorks: &lt;http://www-106.ibm.com/developerworks/library/l-pexcel/&gt;.</p>
<p>&quot;Excel-Dateien mit Perl erstellen - Controller im Gluck&quot; by Peter Dintelmann and Christian Kirsch in the German Unix/web journal iX: &lt;http://www.heise.de/ix/artikel/2001/06/175/&gt;.</p>
<p>Spreadsheet::WriteExcel documentation in Japanese by Takanori Kawai. &lt;http://member.nifty.ne.jp/hippo2000/perltips/Spreadsheet/WriteExcel.htm&gt;.</p>
<p>Oesterly user brushes with fame: &lt;http://oesterly.com/releases/12102000.html&gt;.</p>
<p>The csv2xls program that is part of Text::CSV_XS: &lt;http://search.cpan.org/~hmbrand/Text-CSV_XS/MANIFEST&gt;.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>The following people contributed to the debugging and testing of Spreadsheet::WriteExcel:</p>
<p>Alexander Farber, Andre de Bruin, Arthur@ais, Artur Silveira da Cunha, Bob Rose, Borgar Olsen, Brian Foley, Brian White, Bob Mackay, Cedric Bouvier, Chad Johnson, CPAN testers, Damyan Ivanov, Daniel Berger, Daniel Gardner, Dmitry Kochurov, Eric Frazier, Ernesto Baschny, Felipe Perez Galiana, Gordon Simpson, Hanc Pavel, Harold Bamford, James Holmes, James Wilkinson, Johan Ekenberg, Johann Hanne, Jonathan Scott Duff, J.C. Wren, Kenneth Stacey, Keith Miller, Kyle Krom, Marc Rosenthal, Markus Schmitz, Michael Braig, Michael Buschauer, Mike Blazer, Michael Erickson, Michael W J West, Ning Xie, Paul J. Falbe, Paul Medynski, Peter Dintelmann, Pierre Laplante, Praveen Kotha, Reto Badertscher, Rich Sorden, Shane Ashby, Sharron McKenzie, Shenyu Zheng, Stephan Loescher, Steve Sapovits, Sven Passig, Svetoslav Marinov, Tamas Gulacsi, Troy Daniels, Vahe Sarkissian.</p>
<p>The following people contributed patches, examples or Excel information:</p>
<p>Andrew Benham, Bill Young, Cedric Bouvier, Charles Wybble, Daniel Rentz, David Robins, Franco Venturi, Guy Albertelli, Ian Penman, John Heitmann, Jon Guy, Kyle R. Burton, Pierre-Jean Vouette, Rubio, Marco Geri, Mark Fowler, Matisse Enzer, Sam Kington, Takanori Kawai, Tom O'Sullivan.</p>
<p>Many thanks to Ron McKelvey, Ronzo Consulting for Siemens, who sponsored the development of the formula caching routines.</p>
<p>Many thanks to Cassens Transport who sponsored the development of the embedded charts and autofilters.</p>
<p>Additional thanks to Takanori Kawai for translating the documentation into Japanese.</p>
<p>Gunnar Wolf maintains the Debian distro.</p>
<p>Thanks to Damian Conway for the excellent Parse::RecDescent.</p>
<p>Thanks to Tim Jenness for File::Temp.</p>
<p>Thanks to Michael Meeks and Jody Goldberg for their work on Gnumeric.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Because this software is licensed free of charge, there is no warranty for the software, to the extent permitted by applicable law. Except when otherwise stated in writing the copyright holders and/or other parties provide the software &quot;as is&quot; without warranty of any kind, either expressed or implied, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose. The entire risk as to the quality and performance of the software is with you. Should the software prove defective, you assume the cost of all necessary servicing, repair, or correction.</p>
<p>In no event unless required by applicable law or agreed to in writing will any copyright holder, or any other party who may modify and/or redistribute the software as permitted by the above licence, be liable to you for damages, including any general, special, incidental, or consequential damages arising out of the use or inability to use the software (including but not limited to loss of data or data being rendered inaccurate or losses sustained by you or third parties or a failure of the software to operate with any other software), even if such holder or other party has been advised of the possibility of such damages.</p> <h2>LICENSE</h2>
<p>Either the Perl Artistic Licence &lt;http://dev.perl.org/licenses/artistic.html&gt; or the GPL &lt;http://www.opensource.org/licenses/gpl-license.php&gt;.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p>

<pre>    The ashtray says
    You were up all night.
    When you went to bed
    With your darkest mind.
    Your pillow wept
    And covered your eyes.
    And you finally slept
    While the sun caught fire.
    You've changed.
      -- Jeff Tweedy
</pre> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXII, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
