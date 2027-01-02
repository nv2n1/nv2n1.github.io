---
title: "Spreadsheet::ParseExcel::SaveParser(3)"
name: "spreadsheet-parseexcel-saveparser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseexcel-saveparser/"
description: "Spreadsheet::ParseExcel::SaveParser – Rewrite an existing Excel file."
---

<p>Spreadsheet::ParseExcel::SaveParser – Rewrite an existing Excel file.</p> <h2>SYNOPSIS</h2>
<p>Say we start with an Excel file that looks like this:</p><pre><code>    -----------------------------------------------------
   |   |      A      |      B      |      C      |
    -----------------------------------------------------
   | 1 | Hello       | ...         | ...         |  ...
   | 2 | World       | ...         | ...         |  ...
   | 3 | *Bold text* | ...         | ...         |  ...
   | 4 | ...         | ...         | ...         |  ...
   | 5 | ...         | ...         | ...         |  ...</code></pre><p>Then we process it with the following program:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Spreadsheet::ParseExcel;
    use Spreadsheet::ParseExcel::SaveParser;
    # Open an existing file with SaveParser
    my $parser   = Spreadsheet::ParseExcel::SaveParser-&gt;new();
    my $template = $parser-&gt;Parse('template.xls');
    # Get the first worksheet.
    my $worksheet = $template-&gt;worksheet(0);
    my $row  = 0;
    my $col  = 0;
    # Overwrite the string in cell A1
    $worksheet-&gt;AddCell( $row, $col, 'New string' );
    # Add a new string in cell B1
    $worksheet-&gt;AddCell( $row, $col + 1, 'Newer' );
    # Add a new string in cell C1 with the format from cell A3.
    my $cell = $worksheet-&gt;get_cell( $row + 2, $col );
    my $format_number = $cell-&gt;{FormatNo};
    $worksheet-&gt;AddCell( $row, $col + 2, 'Newest', $format_number );
    # Write over the existing file or write a new file.
    $template-&gt;SaveAs('newfile.xls');</code></pre><p>We should now have an Excel file that looks like this:</p><pre><code>    -----------------------------------------------------
   |   |      A      |      B      |      C      |
    -----------------------------------------------------
   | 1 | New string  | Newer       | *Newest*    |  ...
   | 2 | World       | ...         | ...         |  ...
   | 3 | *Bold text* | ...         | ...         |  ...
   | 4 | ...         | ...         | ...         |  ...
   | 5 | ...         | ...         | ...         |  ...</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Spreadsheet::ParseExcel::SaveParser&quot; module rewrite an existing Excel file by reading it with &quot;Spreadsheet::ParseExcel&quot; and rewriting it with &quot;Spreadsheet::WriteExcel&quot;.</p>  <h2>Parser</h2> <h3><b>new()</b></h3>
<pre>    $parse = new Spreadsheet::ParseExcel::SaveParser();
</pre>
<p>Constructor.</p> <h3><b>Parse()</b></h3>
<pre>    $workbook = $parse-&gt;Parse($sFileName);
    $workbook = $parse-&gt;Parse($sFileName , $formatter);
</pre>
<p>Returns a &quot;Workbook&quot; object. If an error occurs, returns undef.</p>
<p>The optional $formatter is a Formatter Class to format the value of cells.</p> <h2>Workbook</h2>
<p>The &quot;Parse()&quot; method returns a &quot;Spreadsheet::ParseExcel::SaveParser::Workbook&quot; object.</p>
<p>This is a subclass of the Spreadsheet::ParseExcel::Workbook and has the following methods:</p> <h3><b>worksheets()</b></h3>
<p>Returns an array of &quot;Worksheet&quot; objects. This was most commonly used to iterate over the worksheets in a workbook:</p>

<pre>    for my $worksheet ( $workbook-&gt;worksheets() ) {
        ...
    }
</pre> <h3><b>worksheet()</b></h3>
<p>The &quot;worksheet()&quot; method returns a single &quot;Worksheet&quot; object using either its name or index:</p>

<pre>    $worksheet = $workbook-&gt;worksheet('Sheet1');
    $worksheet = $workbook-&gt;worksheet(0);
</pre>
<p>Returns &quot;undef&quot; if the sheet name or index doesn't exist.</p> <h3><b>AddWorksheet()</b></h3>
<pre>    $workbook = $workbook-&gt;AddWorksheet($name, %properties);
</pre>
<p>Create a new Worksheet object of type &quot;Spreadsheet::ParseExcel::Worksheet&quot;.</p>
<p>The %properties hash contains the properties of new Worksheet.</p> <h3>AddFont</h3>
<pre>    $workbook = $workbook-&gt;AddFont(%properties);
</pre>
<p>Create new Font object of type &quot;Spreadsheet::ParseExcel::Font&quot;.</p>
<p>The %properties hash contains the properties of new Font.</p> <h3>AddFormat</h3>
<pre>    $workbook = $workbook-&gt;AddFormat(%properties);
</pre>
<p>The %properties hash contains the properties of new Font.</p> <h2>Worksheet</h2>
<p>Spreadsheet::ParseExcel::SaveParser::Worksheet</p>
<p>Worksheet is a subclass of Spreadsheet::ParseExcel::Worksheet. And has these methods :</p>
<p>The &quot;Worksbook::worksheet()&quot; method returns a &quot;Spreadsheet::ParseExcel::SaveParser::Worksheet&quot; object.</p>
<p>This is a subclass of the Spreadsheet::ParseExcel::Worksheet and has the following methods:</p> <h2>AddCell</h2>
<pre>    $workbook = $worksheet-&gt;AddCell($row, $col, $value, $format [$encoding]);
</pre>
<p>Create new Cell object of type &quot;Spreadsheet::ParseExcel::Cell&quot;.</p>
<p>The $format parameter is the format number rather than a full format object.</p>
<p>To specify just same as another cell, you can set it like below:</p>

<pre>    $row            = 0;
    $col            = 0;
    $worksheet      = $template-&gt;worksheet(0);
    $cell           = $worksheet-&gt;get_cell( $row, $col );
    $format_number  = $cell-&gt;{FormatNo};
    $worksheet-&gt;AddCell($row +1, $coll, 'New data', $format_number);
</pre> <h2>TODO</h2>
<p>Please note that this module is currently (versions 0.50-0.60) undergoing a major restructuring and rewriting.</p> <h2>Known Problems</h2>
<p>You can only rewrite the features that Spreadsheet::WriteExcel supports so macros, graphs and some other features in the original Excel file will be lost. Also, formulas aren't rewritten, only the result of a formula is written.</p>
<p>Only last print area will remain. (Others will be removed)</p> <h2>AUTHOR</h2>
<p>Current maintainer 0.60+: Douglas Wilson dougw@cpan.org</p>
<p>Maintainer 0.40-0.59: John McNamara jmcnamara@cpan.org</p>
<p>Maintainer 0.27-0.33: Gabor Szabo szabgab@cpan.org</p>
<p>Original author: Kawai Takanori kwitknr@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014 Douglas Wilson</p>
<p>Copyright (c) 2009-2013 John McNamara</p>
<p>Copyright (c) 2006-2008 Gabor Szabo</p>
<p>Copyright (c) 2000-2002 Kawai Takanori and Nippon-RAD Co. OP Division</p>
<p>All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
