---
title: "Spreadsheet::ParseExcel(3)"
name: "spreadsheet-parseexcel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseexcel/"
description: "Spreadsheet::ParseExcel – Read information from an Excel file."
---

<p>Spreadsheet::ParseExcel – Read information from an Excel file.</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::ParseExcel;
    my $parser   = Spreadsheet::ParseExcel-&gt;new();
    my $workbook = $parser-&gt;parse('Book1.xls');
    if ( !defined $workbook ) {
        die $parser-&gt;error(), ".\n";
    }
    for my $worksheet ( $workbook-&gt;worksheets() ) {
        my ( $row_min, $row_max ) = $worksheet-&gt;row_range();
        my ( $col_min, $col_max ) = $worksheet-&gt;col_range();
        for my $row ( $row_min .. $row_max ) {
            for my $col ( $col_min .. $col_max ) {
                my $cell = $worksheet-&gt;get_cell( $row, $col );
                next unless $cell;
                print "Row, Col    = ($row, $col)\n";
                print "Value       = ", $cell-&gt;value(),       "\n";
                print "Unformatted = ", $cell-&gt;unformatted(), "\n";
                print "\n";
            }
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Spreadsheet::ParseExcel module can be used to read information from Excel 95-2003 binary files.</p>
<p>The module cannot read files in the Excel 2007 Open XML XLSX format. See the Spreadsheet::XLSX module instead.</p> <h2>Parser</h2> <h3><b>new()</b></h3>
<p>The &quot;new()&quot; method is used to create a new &quot;Spreadsheet::ParseExcel&quot; parser object.</p>

<pre>    my $parser = Spreadsheet::ParseExcel-&gt;new();
</pre>
<p>It is possible to pass a password to decrypt an encrypted file:</p>

<pre>    $parser = Spreadsheet::ParseExcel-&gt;new( Password =&gt; 'secret' );
</pre>
<p>Only the default Excel encryption scheme is currently supported. See &quot;Decryption&quot;.</p>
<p>As an advanced feature it is also possible to pass a call-back handler to the parser to control the parsing of the spreadsheet.</p>

<pre>    $parser = Spreadsheet::ParseExcel-&gt;new(
        CellHandler =&gt; \&amp;cell_handler,
        NotSetCell  =&gt; 1,
    );
</pre>
<p>The call-back can be used to ignore certain cells or to reduce memory usage. See the section &quot;Reducing the memory usage of Spreadsheet::ParseExcel&quot; for more information.</p> <h3>parse($filename, $formatter)</h3>
<p>The Parser &quot;parse()&quot; method returns a &quot;Workbook&quot; object.</p>

<pre>    my $parser   = Spreadsheet::ParseExcel-&gt;new();
    my $workbook = $parser-&gt;parse('Book1.xls');
</pre>
<p>If an error occurs &quot;parse()&quot; returns &quot;undef&quot;. In general, programs should contain a test for failed parsing as follows:</p>

<pre>    my $parser   = Spreadsheet::ParseExcel-&gt;new();
    my $workbook = $parser-&gt;parse('Book1.xls');
    if ( !defined $workbook ) {
        die $parser-&gt;error(), &quot;.\n&quot;;
    }
</pre>
<p>The $filename parameter is generally the file to be parsed. However, it can also be a filehandle or a scalar reference.</p>
<p>The optional $formatter parameter can be an reference to a &quot;Formatter Class&quot; to format the value of cells. This is useful for parsing workbooks with Unicode or Asian characters:</p>

<pre>    my $parser    = Spreadsheet::ParseExcel-&gt;new();
    my $formatter = Spreadsheet::ParseExcel::FmtJapan-&gt;new();
    my $workbook  = $parser-&gt;parse( 'Book1.xls', $formatter );
</pre>
<p>The Spreadsheet::ParseExcel::FmtJapan formatter also supports Unicode. If you encounter any encoding problems with the default formatter try that instead.</p> <h3><b>error()</b></h3>
<p>The Parser &quot;error()&quot; method returns an error string if a &quot;parse()&quot; fails:</p>

<pre>    my $parser   = Spreadsheet::ParseExcel-&gt;new();
    my $workbook = $parser-&gt;parse('Book1.xls');
    if ( !defined $workbook ) {
        die $parser-&gt;error(), &quot;.\n&quot;;
    }
</pre>
<p>If you wish to generate you own error string you can use the &quot;error_code()&quot; method instead (see below). The &quot;error()&quot; and &quot;error_code()&quot; values are as follows:</p>

<pre>    error()                         error_code()
    =======                         ============
    ''                              0
    'File not found'                1
    'No Excel data found in file'   2
    'File is encrypted'             3
</pre>
<p>The &quot;error_code()&quot; method is explained below.</p>
<p>Spreadsheet::ParseExcel will try to decrypt an encrypted Excel file using the default password or a user supplied password passed to &quot;new()&quot;, see above. If these fail the module will return the 'File is encrypted' error. Only the default Excel encryption scheme is currently supported, see &quot;Decryption&quot;.</p> <h3><b>error_code()</b></h3>
<p>The Parser &quot;error_code()&quot; method returns an error code if a &quot;parse()&quot; fails:</p>

<pre>    my $parser   = Spreadsheet::ParseExcel-&gt;new();
    my $workbook = $parser-&gt;parse('Book1.xls');
    if ( !defined $workbook ) {
        die &quot;Got error code &quot;, $parser-&gt;error_code, &quot;.\n&quot;;
    }
</pre>
<p>This can be useful if you wish to employ you own error strings or error handling methods.</p> <h2>Workbook</h2>
<p>A &quot;Spreadsheet::ParseExcel::Workbook&quot; is created via the &quot;Spreadsheet::ParseExcel&quot; &quot;parse()&quot; method:</p>

<pre>    my $parser   = Spreadsheet::ParseExcel-&gt;new();
    my $workbook = $parser-&gt;parse('Book1.xls');
</pre>
<p>The main methods of the Workbook class are:</p>

<pre>    $workbook-&gt;worksheets()
    $workbook-&gt;worksheet()
    $workbook-&gt;worksheet_count()
    $workbook-&gt;get_filename()
</pre>
<p>These more commonly used methods of the Workbook class are outlined below. The other, less commonly used, methods are documented in Spreadsheet::ParseExcel::Worksheet.</p> <h3><b>worksheets()</b></h3>
<p>Returns an array of &quot;Worksheet&quot; objects. This was most commonly used to iterate over the worksheets in a workbook:</p>

<pre>    for my $worksheet ( $workbook-&gt;worksheets() ) {
        ...
    }
</pre> <h3><b>worksheet()</b></h3>
<p>The &quot;worksheet()&quot; method returns a single &quot;Worksheet&quot; object using either its name or index:</p>

<pre>    $worksheet = $workbook-&gt;worksheet('Sheet1');
    $worksheet = $workbook-&gt;worksheet(0);
</pre>
<p>Returns &quot;undef&quot; if the sheet name or index doesn't exist.</p> <h3><b>worksheet_count()</b></h3>
<p>The &quot;worksheet_count()&quot; method returns the number of Worksheet objects in the Workbook.</p>

<pre>    my $worksheet_count = $workbook-&gt;worksheet_count();
</pre> <h3><b>get_filename()</b></h3>
<p>The &quot;get_filename()&quot; method returns the name of the Excel file of &quot;undef&quot; if the data was read from a filehandle rather than a file.</p>

<pre>    my $filename = $workbook-&gt;get_filename();
</pre> <h3>Other Workbook Methods</h3>
<p>For full documentation of the methods available via a Workbook object see Spreadsheet::ParseExcel::Workbook.</p> <h2>Worksheet</h2>
<p>The &quot;Spreadsheet::ParseExcel::Worksheet&quot; class encapsulates the properties of an Excel worksheet.</p>
<p>A Worksheet object is obtained via the &quot;<b>worksheets()</b>&quot; or &quot;<b>worksheet()</b>&quot; methods.</p>

<pre>    for my $worksheet ( $workbook-&gt;worksheets() ) {
        ...
    }
    # Or:
    $worksheet = $workbook-&gt;worksheet('Sheet1');
    $worksheet = $workbook-&gt;worksheet(0);
</pre>
<p>The most commonly used methods of the Worksheet class are:</p>

<pre>    $worksheet-&gt;get_cell()
    $worksheet-&gt;row_range()
    $worksheet-&gt;col_range()
    $worksheet-&gt;get_name()
</pre>
<p>The Spreadsheet::ParseExcel::Worksheet class exposes a lot of methods but in general very few are required unless you are writing an advanced filter.</p>
<p>The most commonly used methods are detailed below. The others are documented in Spreadsheet::ParseExcel::Worksheet.</p> <h3>get_cell($row, $col)</h3>
<p>Return the &quot;Cell&quot; object at row $row and column $col if it is defined. Otherwise returns undef.</p>

<pre>    my $cell = $worksheet-&gt;get_cell($row, $col);
</pre> <h3><b>row_range()</b></h3>
<p>Returns a two-element list &quot;($min, $max)&quot; containing the minimum and maximum defined rows in the worksheet. If there is no row defined $max is smaller than $min.</p>

<pre>    my ( $row_min, $row_max ) = $worksheet-&gt;row_range();
</pre> <h3><b>col_range()</b></h3>
<p>Returns a two-element list &quot;($min, $max)&quot; containing the minimum and maximum of defined columns in the worksheet. If there is no column defined $max is smaller than $min.</p>

<pre>    my ( $col_min, $col_max ) = $worksheet-&gt;col_range();
</pre> <h3><b>get_name()</b></h3>
<p>The &quot;get_name()&quot; method returns the name of the worksheet, such as 'Sheet1'.</p>

<pre>    my $name = $worksheet-&gt;get_name();
</pre> <h3>Other Worksheet Methods</h3>
<p>For other, less commonly used, Worksheet methods see Spreadsheet::ParseExcel::Worksheet.</p> <h2>Cell</h2>
<p>The &quot;Spreadsheet::ParseExcel::Cell&quot; class has the following main methods.</p>

<pre>    $cell-&gt;value()
    $cell-&gt;unformatted()
</pre> <h3><b>value()</b></h3>
<p>The &quot;value()&quot; method returns the formatted value of the cell.</p>

<pre>    my $value = $cell-&gt;value();
</pre>
<p>Formatted in this sense refers to the numeric format of the cell value. For example a number such as 40177 might be formatted as 40,117, 40117.000 or even as the date 2009/12/30.</p>
<p>If the cell doesn't contain a numeric format then the formatted and unformatted cell values are the same, see the &quot;unformatted()&quot; method below.</p>
<p>For a defined $cell the &quot;value()&quot; method will always return a value.</p>
<p>In the case of a cell with formatting but no numeric or string contents the method will return the empty string ''.</p> <h3><b>unformatted()</b></h3>
<p>The &quot;unformatted()&quot; method returns the unformatted value of the cell.</p>

<pre>    my $unformatted = $cell-&gt;unformatted();
</pre>
<p>Returns the cell value without a numeric format. See the &quot;value()&quot; method above.</p> <h3>Other Cell Methods</h3>
<p>For other, less commonly used, Worksheet methods see Spreadsheet::ParseExcel::Cell.</p> <h2>Format</h2>
<p>The &quot;Spreadsheet::ParseExcel::Format&quot; class has the following properties:</p> <h3>Format properties</h3>
<pre>    $format-&gt;{Font}
    $format-&gt;{AlignH}
    $format-&gt;{AlignV}
    $format-&gt;{Indent}
    $format-&gt;{Wrap}
    $format-&gt;{Shrink}
    $format-&gt;{Rotate}
    $format-&gt;{JustLast}
    $format-&gt;{ReadDir}
    $format-&gt;{BdrStyle}
    $format-&gt;{BdrColor}
    $format-&gt;{BdrDiag}
    $format-&gt;{Fill}
    $format-&gt;{Lock}
    $format-&gt;{Hidden}
    $format-&gt;{Style}
</pre>
<p>These properties are generally only of interest to advanced users. Casual users can skip this section.</p> <h3>$format-&gt;{Font}</h3>
<p>Returns the &quot;Font&quot; object for the Format.</p> <h3>$format-&gt;{AlignH}</h3>
<p>Returns the horizontal alignment of the format where the value has the following meaning:</p>

<pre>    0 =&gt; No alignment
    1 =&gt; Left
    2 =&gt; Center
    3 =&gt; Right
    4 =&gt; Fill
    5 =&gt; Justify
    6 =&gt; Center across
    7 =&gt; Distributed/Equal spaced
</pre> <h3>$format-&gt;{AlignV}</h3>
<p>Returns the vertical alignment of the format where the value has the following meaning:</p>

<pre>    0 =&gt; Top
    1 =&gt; Center
    2 =&gt; Bottom
    3 =&gt; Justify
    4 =&gt; Distributed/Equal spaced
</pre> <h3>$format-&gt;{Indent}</h3>
<p>Returns the indent level of the &quot;Left&quot; horizontal alignment.</p> <h3>$format-&gt;{Wrap}</h3>
<p>Returns true if textwrap is on.</p> <h3>$format-&gt;{Shrink}</h3>
<p>Returns true if &quot;Shrink to fit&quot; is set for the format.</p> <h3>$format-&gt;{Rotate}</h3>
<p>Returns the text rotation. In Excel97+, it returns the angle in degrees of the text rotation.</p>
<p>In Excel95 or earlier it returns a value as follows:</p>

<pre>    0 =&gt; No rotation
    1 =&gt; Top down
    2 =&gt; 90 degrees anti-clockwise,
    3 =&gt; 90 clockwise
</pre> <h3>$format-&gt;{JustLast}</h3>
<p>Return true if the &quot;justify last&quot; property is set for the format.</p> <h3>$format-&gt;{ReadDir}</h3>
<p>Returns the direction that the text is read from.</p> <h3>$format-&gt;{BdrStyle}</h3>
<p>Returns an array ref of border styles as follows:</p>

<pre>    [ $left, $right, $top, $bottom ]
</pre> <h3>$format-&gt;{BdrColor}</h3>
<p>Returns an array ref of border color indexes as follows:</p>

<pre>    [ $left, $right, $top, $bottom ]
</pre> <h3>$format-&gt;{BdrDiag}</h3>
<p>Returns an array ref of diagonal border kind, style and color index as follows:</p>

<pre>    [$kind, $style, $color ]
</pre>
<p>Where kind is:</p>

<pre>    0 =&gt; None
    1 =&gt; Right-Down
    2 =&gt; Right-Up
    3 =&gt; Both
</pre> <h3>$format-&gt;{Fill}</h3>
<p>Returns an array ref of fill pattern and color indexes as follows:</p>

<pre>    [ $pattern, $front_color, $back_color ]
</pre> <h3>$format-&gt;{Lock}</h3>
<p>Returns true if the cell is locked.</p> <h3>$format-&gt;{Hidden}</h3>
<p>Returns true if the cell is Hidden.</p> <h3>$format-&gt;{Style}</h3>
<p>Returns true if the format is a Style format.</p> <h2>Font</h2>
<p><i>Spreadsheet::ParseExcel::Font</i></p>
<p>Format class has these properties:</p> <h2>Font Properties</h2>
<pre>    $font-&gt;{Name}
    $font-&gt;{Bold}
    $font-&gt;{Italic}
    $font-&gt;{Height}
    $font-&gt;{Underline}
    $font-&gt;{UnderlineStyle}
    $font-&gt;{Color}
    $font-&gt;{Strikeout}
    $font-&gt;{Super}
</pre> <h3>$font-&gt;{Name}</h3>
<p>Returns the name of the font, for example 'Arial'.</p> <h3>$font-&gt;{Bold}</h3>
<p>Returns true if the font is bold.</p> <h3>$font-&gt;{Italic}</h3>
<p>Returns true if the font is italic.</p> <h3>$font-&gt;{Height}</h3>
<p>Returns the size (height) of the font.</p> <h3>$font-&gt;{Underline}</h3>
<p>Returns true if the font in underlined.</p> <h3>$font-&gt;{UnderlineStyle}</h3>
<p>Returns the style of an underlined font where the value has the following meaning:</p>

<pre>     0 =&gt; None
     1 =&gt; Single
     2 =&gt; Double
    33 =&gt; Single accounting
    34 =&gt; Double accounting
</pre> <h3>$font-&gt;{Color}</h3>
<p>Returns the color index for the font. The mapping to an RGB color is defined by each workbook.</p>
<p>The index can be converted to a RGB string using the &quot;$workbook-&quot;<b>ColorIdxToRGB()</b>&gt; Parser method.</p>
<p>(Older versions of &quot;Spreadsheet::ParseExcel&quot; provided the &quot;ColorIdxToRGB&quot; class method, which is deprecated.)</p> <h3>$font-&gt;{Strikeout}</h3>
<p>Returns true if the font has the strikeout property set.</p> <h3>$font-&gt;{Super}</h3>
<p>Returns one of the following values if the superscript or subscript property of the font is set:</p>

<pre>    0 =&gt; None
    1 =&gt; Superscript
    2 =&gt; Subscript
</pre> <h2>Formatter Class</h2>
<p>Formatters can be passed to the &quot;parse()&quot; method to deal with Unicode or Asian formatting.</p>
<p>Spreadsheet::ParseExcel includes 2 formatter classes. &quot;FmtDefault&quot; and &quot;FmtJapanese&quot;. It is also possible to create a user defined formatting class.</p>
<p>The formatter class &quot;Spreadsheet::ParseExcel::Fmt*&quot; should provide the following functions:</p> <h3>ChkType($self, $is_numeric, $format_index)</h3>
<p>Method to check the type of data in the cell. Should return &quot;Date&quot;, &quot;Numeric&quot; or &quot;Text&quot;. It is passed the following parameters:</p>
<dl> 
<dt>$self</dt> 
<dd>A scalar reference to the Formatter object.</dd> 
<dt>$is_numeric</dt> 
<dd>If true, the value seems to be number.</dd> 
<dt>$format_index</dt> 
<dd>The index number for the cell Format object.</dd>
</dl> <h3>TextFmt($self, $string_data, $string_encoding)</h3>
<p>Converts the string data in the cell into the correct encoding. It is passed the following parameters:</p>
<dl> 
<dt>$self</dt> 
<dd>A scalar reference to the Formatter object.</dd> 
<dt>$string_data</dt> 
<dd>The original string/text data.</dd> 
<dt>$string_encoding</dt> 
<dd>The character encoding of original string/text.</dd>
</dl> <h3>ValFmt($self, $cell, $workbook)</h3>
<p>Convert the original unformatted cell value into the appropriate formatted value. For instance turn a number into a formatted date. It is passed the following parameters:</p>
<dl> 
<dt>$self</dt> 
<dd>A scalar reference to the Formatter object.</dd> 
<dt>$cell</dt> 
<dd>A scalar reference to the Cell object.</dd> 
<dt>$workbook</dt> 
<dd>A scalar reference to the Workbook object.</dd>
</dl> <h3>FmtString($self, $cell, $workbook)</h3>
<p>Get the format string for the Cell. It is passed the following parameters:</p>
<dl> 
<dt>$self</dt> 
<dd>A scalar reference to the Formatter object.</dd> 
<dt>$cell</dt> 
<dd>A scalar reference to the Cell object.</dd> 
<dt>$workbook</dt> 
<dd>A scalar reference to the Workbook object.</dd>
</dl> <h2>Reducing the memory usage of Spreadsheet::ParseExcel</h2>
<p>In some cases a &quot;Spreadsheet::ParseExcel&quot; application may consume a lot of memory when processing a large Excel file and, as a result, may fail to complete. The following explains why this can occur and how to resolve it.</p>
<p>&quot;Spreadsheet::ParseExcel&quot; processes an Excel file in two stages. In the first stage it extracts the Excel binary stream from the OLE container file using &quot;OLE::Storage_Lite&quot;. In the second stage it parses the binary stream to read workbook, worksheet and cell data which it then stores in memory. The majority of the memory usage is required for storing cell data.</p>
<p>The reason for this is that as the Excel file is parsed and each cell is encountered a cell handling function creates a relatively large nested cell object that contains the cell value and all of the data that relates to the cell formatting. For large files (a 10MB Excel file on a 256MB system) this overhead can cause the system to grind to a halt.</p>
<p>However, in a lot of cases when an Excel file is being processed the only information that is required are the cell values. In these cases it is possible to avoid most of the memory overhead by specifying your own cell handling function and by telling Spreadsheet::ParseExcel not to store the parsed cell data. This is achieved by passing a cell handler function to &quot;new()&quot; when creating the parse object. Here is an example.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::ParseExcel;
    my $parser = Spreadsheet::ParseExcel-&gt;new(
        CellHandler =&gt; \&amp;cell_handler,
        NotSetCell  =&gt; 1
    );
    my $workbook = $parser-&gt;parse('file.xls');
    sub cell_handler {
        my $workbook    = $_[0];
        my $sheet_index = $_[1];
        my $row         = $_[2];
        my $col         = $_[3];
        my $cell        = $_[4];
        # Do something useful with the formatted cell value
        print $cell-&gt;value(), &quot;\n&quot;;
    }
</pre>
<p>The user specified cell handler is passed as a code reference to &quot;new()&quot; along with the parameter &quot;NotSetCell&quot; which tells Spreadsheet::ParseExcel not to store the parsed cell. Note, you don't have to iterate over the rows and columns, this happens automatically as part of the parsing.</p>
<p>The cell handler is passed 5 arguments. The first, $workbook, is a reference to the &quot;Spreadsheet::ParseExcel::Workbook&quot; object that represent the parsed workbook. This can be used to access any of the &quot;Spreadsheet::ParseExcel::Workbook&quot; methods, see &quot;Workbook&quot;. The second $sheet_index is the zero-based index of the worksheet being parsed. The third and fourth, $row and $col, are the zero-based row and column number of the cell. The fifth, $cell, is a reference to the &quot;Spreadsheet::ParseExcel::Cell&quot; object. This is used to extract the data from the cell. See &quot;Cell&quot; for more information.</p>
<p>This technique can be useful if you are writing an Excel to database filter since you can put your DB calls in the cell handler.</p>
<p>If you don't want all of the data in the spreadsheet you can add some control logic to the cell handler. For example we can extend the previous example so that it only prints the first 10 rows of the first two worksheets in the parsed workbook by adding some &quot;if()&quot; statements to the cell handler:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::ParseExcel;
    my $parser = Spreadsheet::ParseExcel-&gt;new(
        CellHandler =&gt; \&amp;cell_handler,
        NotSetCell  =&gt; 1
    );
    my $workbook = $parser-&gt;parse('file.xls');
    sub cell_handler {
        my $workbook    = $_[0];
        my $sheet_index = $_[1];
        my $row         = $_[2];
        my $col         = $_[3];
        my $cell        = $_[4];
        # Skip some worksheets and rows (inefficiently).
        return if $sheet_index &gt;= 3;
        return if $row &gt;= 10;
        # Do something with the formatted cell value
        print $cell-&gt;value(), &quot;\n&quot;;
    }
</pre>
<p>However, this still processes the entire workbook. If you wish to save some additional processing time you can abort the parsing after you have read the data that you want, using the workbook &quot;ParseAbort&quot; method:</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Spreadsheet::ParseExcel;
    my $parser = Spreadsheet::ParseExcel-&gt;new(
        CellHandler =&gt; \&amp;cell_handler,
        NotSetCell  =&gt; 1
    );
    my $workbook = $parser-&gt;parse('file.xls');
    sub cell_handler {
        my $workbook    = $_[0];
        my $sheet_index = $_[1];
        my $row         = $_[2];
        my $col         = $_[3];
        my $cell        = $_[4];
        # Skip some worksheets and rows (more efficiently).
        if ( $sheet_index &gt;= 1 and $row &gt;= 10 ) {
            $workbook-&gt;ParseAbort(1);
            return;
        }
        # Do something with the formatted cell value
        print $cell-&gt;value(), &quot;\n&quot;;
    }
</pre> <h2>Decryption</h2>
<p>If a workbook is &quot;protected&quot; then Excel will encrypt the file whether a password is supplied or not. As of version 0.59 Spreadsheet::ParseExcel supports decrypting Excel workbooks using a default or user supplied password. However, only the following encryption scheme is supported:</p>

<pre>    Office 97/2000 Compatible encryption
</pre>
<p>The following encryption methods are not supported:</p>

<pre>    Weak Encryption (XOR)
    RC4, Microsoft Base Cryptographic Provider v1.0
    RC4, Microsoft Base DSS and Diffie-Hellman Cryptographic Provider
    RC4, Microsoft DH SChannel Cryptographic Provider
    RC4, Microsoft Enhanced Cryptographic Provider v1.0
    RC4, Microsoft Enhanced DSS and Diffie-Hellman Cryptographic Provider
    RC4, Microsoft Enhanced RSA and AES Cryptographic Provider
    RC4, Microsoft RSA SChannel Cryptographic Provider
    RC4, Microsoft Strong Cryptographic Provider
</pre>
<p>See the following for more information on Excel encryption: &lt;http://office.microsoft.com/en-us/office-2003-resource-kit/important-aspects-of-password-and-encryption-protection-HA001140311.aspx&gt;.</p> <h2>KNOWN PROBLEMS</h2>
<ul> <li>This module cannot read the values of formulas from files created with Spreadsheet::WriteExcel unless the user specified the values when creating the file (which is generally not the case). The reason for this is that Spreadsheet::WriteExcel writes the formula but not the formula result since it isn't in a position to calculate arbitrary Excel formulas without access to Excel's formula engine.</li> <li>If Excel has date fields where the specified format is equal to the system-default for the short-date locale, Excel does not store the format, but defaults to an internal format which is system dependent. In these cases ParseExcel uses the date format 'yyyy-mm-dd'.</li>
</ul> <h2>REPORTING A BUG</h2>
<p>Please report bugs on GitHub with a complete, working, sample application and a test xls file.</p>
<p>&lt;https://github.com/jmcnamara/spreadsheet-parseexcel/issues&gt;</p> <h2>SEE ALSO</h2>
<ul> <li>xls2csv by Ken Prows &lt;http://search.cpan.org/~ken/xls2csv-1.06/script/xls2csv&gt;.</li> <li>xls2csv and xlscat by H.Merijn Brand (these utilities are part of Spreadsheet::Read, see below).</li> <li>excel2txt by Ken Youens-Clark, &lt;http://search.cpan.org/~kclark/excel2txt/excel2txt&gt;. This is an excellent example of an Excel filter using Spreadsheet::ParseExcel. It can produce CSV, Tab delimited, Html, XML and Yaml.</li> <li>XLSperl by Jon Allen &lt;http://search.cpan.org/~jonallen/XLSperl/bin/XLSperl&gt;. This application allows you to use Perl &quot;one-liners&quot; with Microsoft Excel files.</li> <li>Spreadsheet::XLSX &lt;http://search.cpan.org/~dmow/Spreadsheet-XLSX/lib/Spreadsheet/XLSX.pm&gt; by Dmitry Ovsyanko. A module with a similar interface to Spreadsheet::ParseExcel for parsing Excel 2007 XLSX OpenXML files.</li> <li>Spreadsheet::Read &lt;http://search.cpan.org/~hmbrand/Spreadsheet-Read/Read.pm&gt; by H.Merijn Brand. A single interface for reading several different spreadsheet formats.</li> <li>Spreadsheet::WriteExcel &lt;http://search.cpan.org/~jmcnamara/Spreadsheet-WriteExcel/lib/Spreadsheet/WriteExcel.pm&gt;. A perl module for creating new Excel files.</li> <li>Spreadsheet::ParseExcel::SaveParser &lt;http://search.cpan.org/~jmcnamara/Spreadsheet-ParseExcel/lib/Spreadsheet/ParseExcel/SaveParser.pm&gt;. This is a combination of Spreadsheet::ParseExcel and Spreadsheet::WriteExcel and it allows you to &quot;rewrite&quot; an Excel file. See the following example &lt;http://search.cpan.org/~jmcnamara/Spreadsheet-WriteExcel/lib/Spreadsheet/WriteExcel.pm#MODIFYING_AND_REWRITING_EXCEL_FILES&gt;. It is part of the Spreadsheet::ParseExcel distro.</li> <li>Text::CSV_XS &lt;http://search.cpan.org/~hmbrand/Text-CSV_XS/CSV_XS.pm&gt; by H.Merijn Brand. A fast and rigorous module for reading and writing CSV data. Don't consider rolling your own CSV handling, use this module instead.</li>
</ul> <h2>DONATIONS</h2>
<p>If you'd care to donate to the Spreadsheet::ParseExcel project, you can do so via PayPal: &lt;http://tinyurl.com/7ayes&gt;</p> <h2>TODO</h2>
<ul> <li>The current maintenance work is directed towards making the documentation more useful, improving and simplifying the API, and improving the maintainability of the code base. After that new features will be added.</li> <li>Fix open bugs and documentation for SaveParser.</li> <li>Add Formula support, Hyperlink support, Named Range support.</li> <li>Improve Spreadsheet::ParseExcel::SaveParser compatibility with Spreadsheet::WriteExcel.</li> <li>Improve Unicode and other encoding support. This will probably require dropping support for perls prior to 5.8+.</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>From Kawai Takanori:</p>
<p>First of all, I would like to acknowledge the following valuable programs and modules: XHTML, OLE::Storage and Spreadsheet::WriteExcel.</p>
<p>In no particular order: Yamaji Haruna, Simamoto Takesi, Noguchi Harumi, Ikezawa Kazuhiro, Suwazono Shugo, Hirofumi Morisada, Michael Edwards, Kim Namusk, Slaven Rezic, Grant Stevens, H.Merijn Brand and many many people + Kawai Mikako.</p>
<p>Alexey Mazurin added the decryption facility.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Because this software is licensed free of charge, there is no warranty for the software, to the extent permitted by applicable law. Except when otherwise stated in writing the copyright holders and/or other parties provide the software &quot;as is&quot; without warranty of any kind, either expressed or implied, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose. The entire risk as to the quality and performance of the software is with you. Should the software prove defective, you assume the cost of all necessary servicing, repair, or correction.</p>
<p>In no event unless required by applicable law or agreed to in writing will any copyright holder, or any other party who may modify and/or redistribute the software as permitted by the above licence, be liable to you for damages, including any general, special, incidental, or consequential damages arising out of the use or inability to use the software (including but not limited to loss of data or data being rendered inaccurate or losses sustained by you or third parties or a failure of the software to operate with any other software), even if such holder or other party has been advised of the possibility of such damages.</p> <h2>LICENSE</h2>
<p>Either the Perl Artistic Licence &lt;http://dev.perl.org/licenses/artistic.html&gt; or the GPL &lt;http://www.opensource.org/licenses/gpl-license.php&gt;</p> <h2>AUTHOR</h2>
<p>Current maintainer 0.60+: Douglas Wilson dougw@cpan.org</p>
<p>Maintainer 0.40-0.59: John McNamara jmcnamara@cpan.org</p>
<p>Maintainer 0.27-0.33: Gabor Szabo szabgab@cpan.org</p>
<p>Original author: Kawai Takanori (Hippo2000) kwitknr@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014 Douglas Wilson</p>
<p>Copyright (c) 2009-2013 John McNamara</p>
<p>Copyright (c) 2006-2008 Gabor Szabo</p>
<p>Copyright (c) 2000-2006 Kawai Takanori</p>
<p>All rights reserved. This is free software. You may distribute under the terms of either the GNU General Public License or the Artistic License.</p>
