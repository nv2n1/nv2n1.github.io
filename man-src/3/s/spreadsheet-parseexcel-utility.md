---
title: "Spreadsheet::ParseExcel::Utility(3)"
name: "spreadsheet-parseexcel-utility"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseexcel-utility/"
description: "Spreadsheet::ParseExcel::Utility – Utility functions for Spreadsheet::ParseExcel."
---

<p>Spreadsheet::ParseExcel::Utility – Utility functions for Spreadsheet::ParseExcel.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Spreadsheet::ParseExcel::Utility qw(ExcelFmt ExcelLocaltime LocaltimeExcel);
    # Convert localtime to Excel time
    my $datetime = LocaltimeExcel(11, 10, 12, 23, 2, 64); # 1964-3-23 12:10:11
    print $datetime, "\n"; # 23459.5070717593 (Excel date/time format)
    # Convert Excel Time to localtime
    my @time = ExcelLocaltime($datetime);
    print join(":", @time), "\n";   # 11:10:12:23:2:64:1:0
    # Formatting
    print ExcelFmt('yyyy-mm-dd', $datetime), "\n"; # 1964-3-23
    print ExcelFmt('m-d-yy',     $datetime), "\n"; # 3-23-64
    print ExcelFmt('#,##0',      $datetime), "\n"; # 23,460
    print ExcelFmt('#,##0.00',   $datetime), "\n"; # 23,459.51</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Spreadsheet::ParseExcel::Utility&quot; module provides utility functions for working with ParseExcel and Excel data.</p> <h2>Functions</h2>
<p>&quot;Spreadsheet::ParseExcel::Utility&quot; can export the following functions:</p>

<pre>    ExcelFmt
    ExcelLocaltime
    LocaltimeExcel
    col2int
    int2col
    sheetRef
    xls2csv
</pre>
<p>These functions must be imported implicitly:</p>

<pre>    # Just one function.
    use Spreadsheet::ParseExcel::Utility 'col2int';
    # More than one.
    use Spreadsheet::ParseExcel::Utility qw(ExcelFmt ExcelLocaltime LocaltimeExcel);
</pre> <h3>ExcelFmt($format_string, $number, $is_1904)</h3>
<p>Excel stores data such as dates and currency values as numbers. The way these numbers are displayed is controlled by the number format string for the cell. For example a cell with a number format of '$#,##0.00' for currency and a value of 1234.567 would be displayed as follows:</p>

<pre>    '$#,##0.00' + 1234.567 = '$1,234.57'.
</pre>
<p>The &quot;ExcelFmt()&quot; function tries to emulate this formatting so that the user can convert raw numbers returned by &quot;Spreadsheet::ParseExel&quot; to a desired format. For example:</p>

<pre>    print ExcelFmt('$#,##0.00', 1234.567); # $1,234.57.
</pre>
<p>The syntax of the function is:</p>

<pre>    my $text = ExcelFmt($format_string, $number, $is_1904);
</pre>
<p>Where $format_string is an Excel number format string, $number is a real or integer number and &quot;is_1904&quot; is an optional flag to indicate that dates should use Excel's 1904 epoch instead of the default 1900 epoch.</p>
<p>&quot;ExcelFmt()&quot; is also used internally to convert numbers returned by the &quot;Cell::unformatted()&quot; method to the formatted value returned by the &quot;Cell::value()&quot; method:</p>

<pre>    my $cell = $worksheet-&gt;get_cell( 0, 0 );
    print $cell-&gt;unformatted(), &quot;\n&quot;; # 1234.567
    print $cell-&gt;value(),       &quot;\n&quot;; # $1,234.57
</pre>
<p>The most common usage for &quot;ExcelFmt&quot; is to convert numbers to dates. Dates and times in Excel are represented by real numbers, for example &quot;1 Jan 2001 12:30 PM&quot; is represented by the number 36892.521. The integer part of the number stores the number of days since the epoch and the fractional part stores the percentage of the day. By applying an Excel number format the number is converted to the desired string representation:</p>

<pre>    print ExcelFmt('d mmm yyyy h:mm AM/PM', 36892.521);  # 1 Jan 2001 12:30 PM
</pre>
<p>$is_1904 is an optional flag to indicate that dates should use Excel's 1904 epoch instead of the default 1900 epoch. Excel for Windows generally uses 1900 and Excel for Mac OS uses 1904. The $is1904 flag isn't required very often by a casual user and can usually be ignored.</p> <h3>ExcelLocaltime($excel_datetime, $is_1904)</h3>
<p>The &quot;ExcelLocaltime()&quot; function converts from an Excel date/time number to a &quot;localtime()&quot;-like array of values:</p>

<pre>        my @time = ExcelLocaltime($excel_datetime);
        #    0     1     2      3     4       5      6      7
        my ( $sec, $min, $hour, $day, $month, $year, $wday, $msec ) = @time;
</pre>
<p>The array elements from &quot;(0 .. 6)&quot; are the same as Perl's &quot;localtime()&quot;. The last element $msec is milliseconds. In particular it should be noted that, in common with &quot;localtime()&quot;, the month is zero indexed and the year is the number of years since 1900. This means that you will usually need to do the following:</p>

<pre>        $month++;
        $year += 1900;
</pre>
<p>See also Perl's documentation for <b>localtime()</b>:</p>
<p>The $is_1904 flag is an optional. It is used to indicate that dates should use Excel's 1904 epoch instead of the default 1900 epoch.</p> <h3>LocaltimeExcel($sec, $min, $hour, $day, $month, $year, $wday, $msec, $is_1904)</h3>
<p>The &quot;LocaltimeExcel()&quot; function converts from a &quot;localtime()&quot;-like array of values to an Excel date/time number:</p>

<pre>    $excel_datetime = LocaltimeExcel($sec, $min, $hour, $day, $month, $year, $wday, $msec);
</pre>
<p>The array elements from &quot;(0 .. 6)&quot; are the same as Perl's &quot;localtime()&quot;. The last element $msec is milliseconds. In particular it should be noted that, in common with &quot;localtime()&quot;, the month is zero indexed and the year is the number of years since 1900. See also Perl's documentation for <b>localtime()</b>:</p>
<p>The $wday and $msec elements are usually optional. This time elements can also be zeroed if they aren't of interest:</p>

<pre>                                    # sec, min, hour, day, month, year
    $excel_datetime = LocaltimeExcel( 0,   0,   0,    1,   0,     101 );
    print ExcelFmt('d mmm yyyy', $excel_datetime);  # 1 Jan 2001
</pre>
<p>The $is_1904 flag is also optional. It is used to indicate that dates should use Excel's 1904 epoch instead of the default 1900 epoch.</p> <h3>col2int($column)</h3>
<p>The &quot;col2int()&quot; function converts an Excel column letter to an zero-indexed column number:</p>

<pre>    print col2int('A');  # 0
    print col2int('AA'); # 26
</pre>
<p>This function was contributed by Kevin Mulholland.</p> <h3>int2col($column_number)</h3>
<p>The &quot;int2col()&quot; function converts an zero-indexed Excel column number to a column letter:</p>

<pre>    print int2col(0);  # 'A'
    print int2col(26); # 'AA'
</pre>
<p>This function was contributed by Kevin Mulholland.</p> <h3>sheetRef($cell_string)</h3>
<p>The &quot;sheetRef()&quot; function converts an Excel cell reference in 'A1' notation to a zero-indexed &quot;(row, col)&quot; pair.</p>

<pre>    my ($row, $col) = sheetRef('A1'); # ( 0, 0 )
    my ($row, $col) = sheetRef('C2'); # ( 1, 2 )
</pre>
<p>This function was contributed by Kevin Mulholland.</p> <h3>xls2csv($filename, $region, $rotate)</h3>
<p>The &quot;xls2csv()&quot; function converts a section of an Excel file into a CSV text string.</p>

<pre>    $csv_text = xls2csv($filename, $region, $rotate);
</pre>
<p>Where:</p>

<pre>    $region = &quot;sheet-colrow:colrow&quot;
    For example '1-A1:B2' means 'A1:B2' for sheet 1.
    and
    $rotate  = 0 or 1 (output is rotated/transposed or not)
</pre>
<p>This function requires &quot;Text::CSV_XS&quot; to be installed. It was contributed by Kevin Mulholland along with the &quot;xls2csv&quot; script in the &quot;sample&quot; directory of the distro.</p>
<p>See also the following xls2csv utilities: Ken Prows' &quot;xls2csv&quot;: http://search.cpan.org/~ken/xls2csv/script/xls2csv and H.Merijn Brand's &quot;xls2csv&quot; (which is part of Spreadsheet::Read): http://search.cpan.org/~hmbrand/Spreadsheet-Read/</p> <h2>AUTHOR</h2>
<p>Current maintainer 0.60+: Douglas Wilson dougw@cpan.org</p>
<p>Maintainer 0.40-0.59: John McNamara jmcnamara@cpan.org</p>
<p>Maintainer 0.27-0.33: Gabor Szabo szabgab@cpan.org</p>
<p>Original author: Kawai Takanori kwitknr@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014 Douglas Wilson</p>
<p>Copyright (c) 2009-2013 John McNamara</p>
<p>Copyright (c) 2006-2008 Gabor Szabo</p>
<p>Copyright (c) 2000-2006 Kawai Takanori</p>
<p>All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
