---
title: "Excel::Writer::XLSX::Utility(3)"
name: "excel-writer-xlsx-utility"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-utility/"
description: "Utility – Helper functions for Excel::Writer::XLSX."
---

<p>Utility – Helper functions for Excel::Writer::XLSX.</p> <h2>SYNOPSIS</h2>
<p>Functions to help with some common tasks when using Excel::Writer::XLSX.</p><p>These functions mainly relate to dealing with rows and columns in A1 notation and to handling dates and times.</p><pre><code>    use Excel::Writer::XLSX::Utility;                     # Import everything
    ($row, $col)    = xl_cell_to_rowcol( 'C2' );          # (1, 2)
    $str            = xl_rowcol_to_cell( 1, 2 );          # C2
    $str            = xl_col_to_name( 702 );              # AAA
    $str            = xl_inc_col( 'Z1'  );                # AA1
    $str            = xl_dec_col( 'AA1' );                # Z1
    $date           = xl_date_list(2002, 1, 1);           # 37257
    $date           = xl_parse_date( '11 July 1997' );    # 35622
    $time           = xl_parse_time( '3:21:36 PM' );      # 0.64
    $date           = xl_decode_date_EU( '13 May 2002' ); # 37389</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a set of functions to help with some common tasks encountered when using the Excel::Writer::XLSX module. The two main categories of function are:</p>
<p>Row and column functions: these are used to deal with Excel's A1 representation of cells. The functions in this category are:</p>

<pre>    xl_rowcol_to_cell
    xl_cell_to_rowcol
    xl_col_to_name
    xl_range
    xl_range_formula
    xl_inc_row
    xl_dec_row
    xl_inc_col
    xl_dec_col
</pre>
<p>Date and Time functions: these are used to convert dates and times to the numeric format used by Excel. The functions in this category are:</p>

<pre>    xl_date_list
    xl_date_1904
    xl_parse_time
    xl_parse_date
    xl_parse_date_init
    xl_decode_date_EU
    xl_decode_date_US
</pre>
<p>All of these functions are exported by default. However, you can use import lists if you wish to limit the functions that are imported:</p>

<pre>    use Excel::Writer::XLSX::Utility;                  # Import everything
    use Excel::Writer::XLSX::Utility qw(xl_date_list); # xl_date_list only
    use Excel::Writer::XLSX::Utility qw(:rowcol);      # Row/col functions
    use Excel::Writer::XLSX::Utility qw(:dates);       # Date functions
</pre> <h2>ROW AND COLUMN FUNCTIONS</h2>
<p>Excel::Writer::XLSX supports two forms of notation to designate the position of cells: Row-column notation and A1 notation.</p>
<p>Row-column notation uses a zero based index for both row and column while A1 notation uses the standard Excel alphanumeric sequence of column letter and 1-based row. Columns range from A to XFD, i.e. 0 to 16,383, rows range from 0 to 1,048,575 in Excel 2007+. For example:</p>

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
    $worksheet-&gt;write( 'H2', '=H7+1' );
</pre>
<p>The functions in the following sections can be used for dealing with A1 notation, for example:</p>

<pre>    ( $row, $col ) = xl_cell_to_rowcol('C2');    # (1, 2)
    $str           = xl_rowcol_to_cell( 1, 2 );  # C2
</pre>
<p>Cell references in Excel can be either relative or absolute. Absolute references are prefixed by the dollar symbol as shown below:</p>

<pre>    A1      # Column and row are relative
    $A1     # Column is absolute and row is relative
    A$1     # Column is relative and row is absolute
    $A$1    # Column and row are absolute
</pre>
<p>An absolute reference only makes a difference if the cell is copied. Refer to the Excel documentation for further details. All of the following functions support absolute references.</p> <h3>xl_rowcol_to_cell($row, $col, $row_absolute, $col_absolute)</h3>
<pre>    Parameters: $row:           Integer
                $col:           Integer
                $row_absolute:  Boolean (1/0) [optional, default is 0]
                $col_absolute:  Boolean (1/0) [optional, default is 0]
    Returns:    A string in A1 cell notation
</pre>
<p>This function converts a zero based row and column cell reference to a A1 style string:</p>

<pre>    $str = xl_rowcol_to_cell( 0, 0 );    # A1
    $str = xl_rowcol_to_cell( 0, 1 );    # B1
    $str = xl_rowcol_to_cell( 1, 0 );    # A2
</pre>
<p>The optional parameters $row_absolute and $col_absolute can be used to indicate if the row or column is absolute:</p>

<pre>    $str = xl_rowcol_to_cell( 0, 0, 0, 1 );    # $A1
    $str = xl_rowcol_to_cell( 0, 0, 1, 0 );    # A$1
    $str = xl_rowcol_to_cell( 0, 0, 1, 1 );    # $A$1
</pre>
<p>See above for an explanation of absolute cell references.</p> <h3>xl_cell_to_rowcol($string)</h3>
<pre>    Parameters: $string         String in A1 format
    Returns:    List            ($row, $col)
</pre>
<p>This function converts an Excel cell reference in A1 notation to a zero based row and column. The function will also handle Excel's absolute, &quot;$&quot;, cell notation.</p>

<pre>    my ( $row, $col ) = xl_cell_to_rowcol('A1');      # (0, 0)
    my ( $row, $col ) = xl_cell_to_rowcol('B1');      # (0, 1)
    my ( $row, $col ) = xl_cell_to_rowcol('C2');      # (1, 2)
    my ( $row, $col ) = xl_cell_to_rowcol('$C2');     # (1, 2)
    my ( $row, $col ) = xl_cell_to_rowcol('C$2');     # (1, 2)
    my ( $row, $col ) = xl_cell_to_rowcol('$C$2');    # (1, 2)
</pre> <h3>xl_col_to_name($col, $col_absolute)</h3>
<pre>    Parameters: $col:           Integer
                $col_absolute:  Boolean (1/0) [optional, default is 0]
    Returns:    A column string name.
</pre>
<p>This function converts a zero based column reference to a string:</p>

<pre>    $str = xl_col_to_name(0);      # A
    $str = xl_col_to_name(1);      # B
    $str = xl_col_to_name(702);    # AAA
</pre>
<p>The optional parameter $col_absolute can be used to indicate if the column is absolute:</p>

<pre>    $str = xl_col_to_name( 0, 0 );    # A
    $str = xl_col_to_name( 0, 1 );    # $A
    $str = xl_col_to_name( 1, 1 );    # $B
</pre> <h3>xl_range($row_1, $row_2, $col_1, $col_2, $row_abs_1, $row_abs_2, $col_abs_1, $col_abs_2)</h3>
<pre>    Parameters: $sheetname      String
                $row_1:         Integer
                $row_2:         Integer
                $col_1:         Integer
                $col_2:         Integer
                $row_abs_1:     Boolean (1/0) [optional, default is 0]
                $row_abs_2:     Boolean (1/0) [optional, default is 0]
                $col_abs_1:     Boolean (1/0) [optional, default is 0]
                $col_abs_2:     Boolean (1/0) [optional, default is 0]
    Returns:    A worksheet range formula as a string.
</pre>
<p>This function converts zero based row and column cell references to an A1 style range string:</p>

<pre>    my $str = xl_range( 0, 9, 0, 0 );          # A1:A10
    my $str = xl_range( 1, 8, 2, 2 );          # C2:C9
    my $str = xl_range( 0, 3, 0, 4 );          # A1:E4
    my $str = xl_range( 0, 3, 0, 4, 1 );       # A$1:E4
    my $str = xl_range( 0, 3, 0, 4, 1, 1 );    # A$1:E$
    my $str = xl_range( 0, 0, 0, 0 );          # A1
</pre> <h3>xl_range_formula($sheetname, $row_1, $row_2, $col_1, $col_2)</h3>
<pre>    Parameters: $sheetname      String
                $row_1:         Integer
                $row_2:         Integer
                $col_1:         Integer
                $col_2:         Integer
    Returns:    A worksheet range formula as a string.
</pre>
<p>This function converts zero based row and column cell references to an A1 style formula string:</p>

<pre>    my $str = xl_range_formula( 'Sheet1', 0, 9,  0, 0 ); # =Sheet1!$A$1:$A$10
    my $str = xl_range_formula( 'Sheet2', 6, 65, 1, 1 ); # =Sheet2!$B$7:$B$66
    my $str = xl_range_formula( 'New data', 1, 8, 2, 2 );# ='New data'!$C$2:$C$9
</pre>
<p>This is useful for setting ranges in Chart objects:</p>

<pre>    $chart-&gt;add_series(
        categories =&gt; xl_range_formula( 'Sheet1', 1, 9, 0, 0 ),
        values     =&gt; xl_range_formula( 'Sheet1', 1, 9, 1, 1 ),
    );
    # Which is the same as:
    $chart-&gt;add_series(
        categories =&gt; '=Sheet1!$A$2:$A$10',
        values     =&gt; '=Sheet1!$B$2:$B$10',
    );
</pre> <h3>xl_inc_row($string)</h3>
<pre>    Parameters: $string, a string in A1 format
    Returns:    Incremented string in A1 format
</pre>
<p>This functions takes a cell reference string in A1 notation and increments the row. The function will also handle Excel's absolute, &quot;$&quot;, cell notation:</p>

<pre>    my $str = xl_inc_row( 'A1' );      # A2
    my $str = xl_inc_row( 'B$2' );     # B$3
    my $str = xl_inc_row( '$C3' );     # $C4
    my $str = xl_inc_row( '$D$4' );    # $D$5
</pre> <h3>xl_dec_row($string)</h3>
<pre>    Parameters: $string, a string in A1 format
    Returns:    Decremented string in A1 format
</pre>
<p>This functions takes a cell reference string in A1 notation and decrements the row. The function will also handle Excel's absolute, &quot;$&quot;, cell notation:</p>

<pre>    my $str = xl_dec_row( 'A2' );      # A1
    my $str = xl_dec_row( 'B$3' );     # B$2
    my $str = xl_dec_row( '$C4' );     # $C3
    my $str = xl_dec_row( '$D$5' );    # $D$4
</pre> <h3>xl_inc_col($string)</h3>
<pre>    Parameters: $string, a string in A1 format
    Returns:    Incremented string in A1 format
</pre>
<p>This functions takes a cell reference string in A1 notation and increments the column. The function will also handle Excel's absolute, &quot;$&quot;, cell notation:</p>

<pre>    my $str = xl_inc_col( 'A1' );      # B1
    my $str = xl_inc_col( 'Z1' );      # AA1
    my $str = xl_inc_col( '$B1' );     # $C1
    my $str = xl_inc_col( '$D$5' );    # $E$5
</pre> <h3>xl_dec_col($string)</h3>
<pre>    Parameters: $string, a string in A1 format
    Returns:    Decremented string in A1 format
</pre>
<p>This functions takes a cell reference string in A1 notation and decrements the column. The function will also handle Excel's absolute, &quot;$&quot;, cell notation:</p>

<pre>    my $str = xl_dec_col( 'B1' );      # A1
    my $str = xl_dec_col( 'AA1' );     # Z1
    my $str = xl_dec_col( '$C1' );     # $B1
    my $str = xl_dec_col( '$E$5' );    # $D$5
</pre> <h3>xl_cell_autofit_width($string)</h3>
<pre>    Parameters: $string, The string to calculate the cell width for.
    Returns:    The string autofit width in pixels. Returns 0 if the string is empty.
</pre>
<p>This function calculates the width required to auto-fit a string in a cell:</p>

<pre>    my $width = xl_cell_autofit_width($string);
</pre>
<p>The Worksheet autofit() method can be used to auto-fit cell data to the optimal column width. However, in some cases you may wish to handle auto-fitting yourself and apply additional logic to limit the maximum and minimum ranges.</p>
<p>The xl_cell_autofit_width() function can be used to perform the required calculation. It works by estimating the pixel width of a string based on the width of each character. It also adds a 7 pixel padding for the cell boundary in the same way that Excel does.</p>
<p>You can use the calculated width in conjunction with Worksheet set_column_pixels() method.</p> <h2>TIME AND DATE FUNCTIONS</h2>
<p>Dates and times in Excel are represented by real numbers, for example &quot;Jan 1 2001 12:30:14 PM&quot; is represented by the number 36892.521.</p>
<p>The integer part of the number stores the number of days since the epoch and the fractional part stores the percentage of the day in seconds.</p>
<p>A date or time in Excel is like any other number. To display the number as a date you must apply a number format to it: Refer to the set_num_format() method in the Excel::Writer::XLSX documentation:</p>

<pre>    $date = xl_date_list( 2001, 1, 1, 12, 30 );
    $format-&gt;set_num_format( 'mmm d yyyy hh:mm AM/PM' );
    $worksheet-&gt;write( 'A1', $date, $format );    # Jan 1 2001 12:30 PM
</pre>
<p>The date handling functions below are supplied for historical reasons. In the current version of the module it is easier to just use the write_date_time() function to write dates or times. See the DATES AND TIME IN EXCEL section of the main Excel::Writer::XLSX documentation for details.</p>
<p>In addition to using the functions below you must install the Date::Manip and Date::Calc modules. See REQUIREMENTS and the individual requirements of each functions.</p>
<p>For a &quot;DateTime.pm&quot; solution see the DateTime::Format::Excel module.</p> <h3>xl_date_list($years, $months, $days, $hours, $minutes, $seconds)</h3>
<pre>    Parameters: $years:         Integer
                $months:        Integer [optional, default is 1]
                $days:          Integer [optional, default is 1]
                $hours:         Integer [optional, default is 0]
                $minutes:       Integer [optional, default is 0]
                $seconds:       Float   [optional, default is 0]
    Returns:    A number that represents an Excel date
                or undef for an invalid date.
    Requires:   Date::Calc
</pre>
<p>This function converts an array of data into a number that represents an Excel date. All of the parameters are optional except for $years.</p>

<pre>    $date1 = xl_date_list( 2002, 1, 2 );                # 2 Jan 2002
    $date2 = xl_date_list( 2002, 1, 2, 12 );            # 2 Jan 2002 12:00 pm
    $date3 = xl_date_list( 2002, 1, 2, 12, 30 );        # 2 Jan 2002 12:30 pm
    $date4 = xl_date_list( 2002, 1, 2, 12, 30, 45 );    # 2 Jan 2002 12:30:45 pm
</pre>
<p>This function can be used in conjunction with functions that parse date and time strings. In fact it is used in most of the following functions.</p> <h3>xl_parse_time($string)</h3>
<pre>    Parameters: $string, a textual representation of a time
    Returns:    A number that represents an Excel time
                or undef for an invalid time.
</pre>
<p>This function converts a time string into a number that represents an Excel time. The following time formats are valid:</p>

<pre>    hh:mm       [AM|PM]
    hh:mm       [AM|PM]
    hh:mm:ss    [AM|PM]
    hh:mm:ss.ss [AM|PM]
</pre>
<p>The meridian, AM or PM, is optional and case insensitive. A 24 hour time is assumed if the meridian is omitted.</p>

<pre>    $time1 = xl_parse_time( '12:18' );
    $time2 = xl_parse_time( '12:18:14' );
    $time3 = xl_parse_time( '12:18:14 AM' );
    $time4 = xl_parse_time( '1:18:14 AM' );
</pre>
<p>Time in Excel is expressed as a fraction of the day in seconds. Therefore you can calculate an Excel time as follows:</p>

<pre>    $time = ( $hours * 3600 + $minutes * 60 + $seconds ) / ( 24 * 60 * 60 );
</pre> <h3>xl_parse_date($string)</h3>
<pre>    Parameters: $string, a textual representation of a date and time
    Returns:    A number that represents an Excel date
                or undef for an invalid date.
    Requires:   Date::Manip and Date::Calc
</pre>
<p>This function converts a date and time string into a number that represents an Excel date.</p>
<p>The parsing is performed using the ParseDate() function of the Date::Manip module. Refer to the &quot;Date::Manip&quot; documentation for further information about the date and time formats that can be parsed. In order to use this function you will probably have to initialise some &quot;Date::Manip&quot; variables via the xl_parse_date_init() function, see below.</p>

<pre>    xl_parse_date_init( &quot;DateFormat=non-US&quot; );
    $date1 = xl_parse_date( &quot;11/7/97&quot; );
    $date2 = xl_parse_date( &quot;Friday 11 July 1997&quot; );
    $date3 = xl_parse_date( &quot;10:30 AM Friday 11 July 1997&quot; );
    $date4 = xl_parse_date( &quot;Today&quot; );
    $date5 = xl_parse_date( &quot;Yesterday&quot; );
</pre>
<p>Note, if you parse a string that represents a time but not a date this function will add the current date. If you want the time without the date you can do something like the following:</p>

<pre>    $time  = xl_parse_date( &quot;10:30 AM&quot; );
    $time -= int( $time );
</pre> <h3>xl_parse_date_init(&quot;variable=value&quot;, ...)</h3>
<pre>    Parameters: A list of Date::Manip variable strings
    Returns:    A list of all the Date::Manip strings
    Requires:   Date::Manip
</pre>
<p>This function is used to initialise variables required by the Date::Manip module. You should call this function before calling xl_parse_date(). It need only be called once.</p>
<p>This function is a thin wrapper for the Date::Manip::Date_Init() function. You can use Date_Init() directly if you wish. Refer to the &quot;Date::Manip&quot; documentation for further information.</p>

<pre>    xl_parse_date_init( &quot;DateFormat=non-US&quot; );
    $date1 = xl_parse_date( &quot;11/7/97&quot; );    # July 11th 1997
</pre> <h3>xl_decode_date_EU($string)</h3>
<pre>    Parameters: $string, a textual representation of a date and time
    Returns:    A number that represents an Excel date
                or undef for an invalid date.
    Requires:   Date::Calc
</pre>
<p>This function converts a date and time string into a number that represents an Excel date.</p>
<p>The date parsing is performed using the Decode_Date_EU() function of the Date::Calc module. Refer to the &quot;Date::Calc&quot; documentation for further information about the date formats that can be parsed. Also note the following from the &quot;Date::Calc&quot; documentation:</p>
<p>&quot;If the year is given as one or two digits only (i.e., if the year is less than 100), it is mapped to the window 1970 -2069 as follows:&quot;</p>

<pre>     0 &lt;= $year &lt;  70  ==&gt;  $year += 2000;
    70 &lt;= $year &lt; 100  ==&gt;  $year += 1900;
</pre>
<p>The time portion of the string is parsed using the xl_parse_time() function described above.</p>
<p>Note: the EU in the function name means that a European date format is assumed if it is not clear from the string. See the first example below.</p>

<pre>    $date1 = xl_decode_date_EU( &quot;11/7/97&quot; );                    #11 July 1997
    $date2 = xl_decode_date_EU( &quot;Sat 12 Sept 1998&quot; );
    $date3 = xl_decode_date_EU( &quot;4:30 AM Sat 12 Sept 1998&quot; );
</pre> <h3>xl_decode_date_US($string)</h3>
<pre>    Parameters: $string, a textual representation of a date and time
    Returns:    A number that represents an Excel date
                or undef for an invalid date.
    Requires:   Date::Calc
</pre>
<p>This function converts a date and time string into a number that represents an Excel date.</p>
<p>The date parsing is performed using the Decode_Date_US() function of the Date::Calc module. Refer to the &quot;Date::Calc&quot; documentation for further information about the date formats that can be parsed. Also note the following from the &quot;Date::Calc&quot; documentation:</p>
<p>&quot;If the year is given as one or two digits only (i.e., if the year is less than 100), it is mapped to the window 1970 -2069 as follows:&quot;</p>

<pre>     0 &lt;= $year &lt;  70  ==&gt;  $year += 2000;
    70 &lt;= $year &lt; 100  ==&gt;  $year += 1900;
</pre>
<p>The time portion of the string is parsed using the xl_parse_time() function described above.</p>
<p>Note: the US in the function name means that an American date format is assumed if it is not clear from the string. See the first example below.</p>

<pre>    $date1 = xl_decode_date_US( &quot;11/7/97&quot; );                 # 7 November 1997
    $date2 = xl_decode_date_US( &quot;Sept 12 Saturday 1998&quot; );
    $date3 = xl_decode_date_US( &quot;4:30 AM Sept 12 Sat 1998&quot; );
</pre> <h3>xl_date_1904($date)</h3>
<pre>    Parameters: $date, an Excel date with a 1900 epoch
    Returns:    an Excel date with a 1904 epoch or zero if
                the $date is before 1904
</pre>
<p>This function converts an Excel date based on the 1900 epoch into a date based on the 1904 epoch.</p>

<pre>    $date1 = xl_date_list( 2002, 1, 13 );    # 13 Jan 2002, 1900 epoch
    $date2 = xl_date_1904( $date1 );         # 13 Jan 2002, 1904 epoch
</pre>
<p>See also the set_1904() workbook method in the Excel::Writer::XLSX documentation.</p> <h2>REQUIREMENTS</h2>
<p>The date and time functions require functions from the Date::Manip and Date::Calc modules. The required functions are &quot;autoused&quot; from these modules so that you do not have to install them unless you wish to use the date and time routines. Therefore it is possible to use the row and column functions without having &quot;Date::Manip&quot; and &quot;Date::Calc&quot; installed.</p>
<p>For more information about &quot;autousing&quot; refer to the documentation on the &quot;autouse&quot; pragma.</p> <h2>BUGS</h2>
<p>When using the autoused functions from &quot;Date::Manip&quot; and &quot;Date::Calc&quot; on Perl 5.6.0 with &quot;-w&quot; you will get a warning like this:</p>

<pre>    &quot;Subroutine xxx redefined ...&quot;
</pre>
<p>The current workaround for this is to put &quot;use warnings;&quot; near the beginning of your program.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
