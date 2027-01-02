---
title: "Spreadsheet::ParseExcel::Cell(3)"
name: "spreadsheet-parseexcel-cell"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseexcel-cell/"
description: "Spreadsheet::ParseExcel::Cell – A class for Cell data and formatting."
---

<p>Spreadsheet::ParseExcel::Cell – A class for Cell data and formatting.</p> <h2>SYNOPSIS</h2>
<pre><code>See the documentation for Spreadsheet::ParseExcel.</code></pre><h2>DESCRIPTION</h2>
<p>This module is used in conjunction with Spreadsheet::ParseExcel. See the documentation for Spreadsheet::ParseExcel.</p> <h2>Methods</h2>
<p>The following Cell methods are available:</p>

<pre>    $cell-&gt;value()
    $cell-&gt;unformatted()
    $cell-&gt;get_format()
    $cell-&gt;type()
    $cell-&gt;encoding()
    $cell-&gt;is_merged()
    $cell-&gt;get_rich_text()
    $cell-&gt;get_hyperlink()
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
<p>Returns the cell value without a numeric format. See the &quot;value()&quot; method above.</p> <h3><b>get_format()</b></h3>
<p>The &quot;get_format()&quot; method returns the Spreadsheet::ParseExcel::Format object for the cell.</p>

<pre>    my $format = $cell-&gt;get_format();
</pre>
<p>If a user defined format hasn't been applied to the cell then the default cell format is returned.</p> <h3><b>type()</b></h3>
<p>The &quot;type()&quot; method returns the type of cell such as Text, Numeric or Date. If the type was detected as Numeric, and the Cell Format matches &quot;m{^[dmy][-\\/dmy]*$}i&quot;, it will be treated as a Date type.</p>

<pre>    my $type = $cell-&gt;type();
</pre>
<p>See also &quot;Dates and Time in Excel&quot;.</p> <h3><b>encoding()</b></h3>
<p>The &quot;encoding()&quot; method returns the character encoding of the cell.</p>

<pre>    my $encoding = $cell-&gt;encoding();
</pre>
<p>This method is only of interest to developers. In general Spreadsheet::ParseExcel will return all character strings in UTF-8 regardless of the encoding used by Excel.</p>
<p>The &quot;encoding()&quot; method returns one of the following values:</p>
<ul> <li>0: Unknown format. This shouldn't happen. In the default case the format should be 1.</li> <li>1: 8bit ASCII or single byte UTF-16. This indicates that the characters are encoded in a single byte. In Excel 95 and earlier This usually meant ASCII or an international variant. In Excel 97 it refers to a compressed UTF-16 character string where all of the high order bytes are 0 and are omitted to save space.</li> <li>2: UTF-16BE.</li> <li>3: Native encoding. In Excel 95 and earlier this encoding was used to represent multi-byte character encodings such as SJIS.</li>
</ul> <h3><b>is_merged()</b></h3>
<p>The &quot;is_merged()&quot; method returns true if the cell is merged.</p>

<pre>    my $is_merged = $cell-&gt;is_merged();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_rich_text()</b></h3>
<p>The &quot;get_rich_text()&quot; method returns an array ref of font information about each string block in a &quot;rich&quot;, i.e. multi-format, string.</p>

<pre>    my $rich_text = $cell-&gt;get_rich_text();
</pre>
<p>The return value is an arrayref of arrayrefs in the form:</p>

<pre>    [
        [ $start_position, $font_object ],
         ...,
    ]
</pre>
<p>Returns undef if the property isn't set.</p> <h3><b>get_hyperlink()</b></h3>
<p>If a cell contains a hyperlink, the &quot;get_hyperlink()&quot; method returns an array ref of information about it.</p>
<p>A cell can contain at most one hyperlink. If it does, it contains no other value.</p>
<p>Otherwise, it returns undef;</p>
<p>The array contains:</p>
<ul> <li>0: Description (what's displayed); undef if not present</li> <li>1: Link, converted to an appropriate URL - Note: Relative links are based on the input file. %REL% is used if the input file is unknown (e.g. a file handle or scalar)</li> <li>2: Target - target frame (or undef if none)</li>
</ul> <h2>Dates and Time in Excel</h2>
<p>Dates and times in Excel are represented by real numbers, for example &quot;Jan 1 2001 12:30 PM&quot; is represented by the number 36892.521.</p>
<p>The integer part of the number stores the number of days since the epoch and the fractional part stores the percentage of the day.</p>
<p>A date or time in Excel is just like any other number. The way in which it is displayed is controlled by the number format:</p>

<pre>    Number format               $cell-&gt;value()            $cell-&gt;unformatted()
    =============               ==============            ==============
    'dd/mm/yy'                  '28/02/08'                39506.5
    'mm/dd/yy'                  '02/28/08'                39506.5
    'd-m-yyyy'                  '28-2-2008'               39506.5
    'dd/mm/yy hh:mm'            '28/02/08 12:00'          39506.5
    'd mmm yyyy'                '28 Feb 2008'             39506.5
    'mmm d yyyy hh:mm AM/PM'    'Feb 28 2008 12:00 PM'    39506.5
</pre>
<p>The Spreadsheet::ParseExcel::Utility module contains a function called &quot;ExcelLocaltime&quot; which will convert between an unformatted Excel date/time number and a &quot;localtime()&quot; like array.</p>
<p>For date conversions using the CPAN &quot;DateTime&quot; framework see DateTime::Format::Excel http://search.cpan.org/search?dist=DateTime-Format-Excel</p> <h2>AUTHOR</h2>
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
