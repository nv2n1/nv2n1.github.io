---
title: "Spreadsheet::ParseExcel::Workbook(3)"
name: "spreadsheet-parseexcel-workbook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseexcel-workbook/"
description: "Spreadsheet::ParseExcel::Workbook – A class for Workbooks."
---

<h3><b>get_active_sheet()</b></h3>
<p>Return the number of the active (open) worksheet (at the time the workbook was saved. May return undef.</p> <h2>NAME</h2>
<p>Spreadsheet::ParseExcel::Workbook - A class for Workbooks.</p> <h2>SYNOPSIS</h2>
<pre><code>See the documentation for Spreadsheet::ParseExcel.</code></pre><h2>DESCRIPTION</h2>
<p>This module is used in conjunction with Spreadsheet::ParseExcel. See the documentation for Spreadsheet::ParseExcel.</p> <h2>Methods</h2>
<p>The following Workbook methods are available:</p>

<pre>    $workbook-&gt;worksheets()
    $workbook-&gt;worksheet()
    $workbook-&gt;worksheet_count()
    $workbook-&gt;get_filename()
    $workbook-&gt;get_print_areas()
    $workbook-&gt;get_print_titles()
    $workbook-&gt;using_1904_date()
</pre> <h3><b>worksheets()</b></h3>
<p>The &quot;worksheets()&quot; method returns an array of Worksheet objects. This was most commonly used to iterate over the worksheets in a workbook:</p>

<pre>    for my $worksheet ( $workbook-&gt;worksheets() ) {
        ...
    }
</pre> <h3><b>worksheet()</b></h3>
<p>The &quot;worksheet()&quot; method returns a single &quot;Worksheet&quot; object using either its name or index:</p>

<pre>    $worksheet = $workbook-&gt;worksheet('Sheet1');
    $worksheet = $workbook-&gt;worksheet(0);
</pre>
<p>Returns &quot;undef&quot; if the sheet name or index doesn't exist.</p> <h3><b>worksheet_count()</b></h3>
<p>The &quot;worksheet_count()&quot; method returns the number of Woksheet objects in the Workbook.</p>

<pre>    my $worksheet_count = $workbook-&gt;worksheet_count();
</pre> <h3><b>get_filename()</b></h3>
<p>The &quot;get_filename()&quot; method returns the name of the Excel file of &quot;undef&quot; if the data was read from a filehandle rather than a file.</p>

<pre>    my $filename = $workbook-&gt;get_filename();
</pre> <h3><b>get_print_areas()</b></h3>
<p>The &quot;get_print_areas()&quot; method returns an array ref of print areas.</p>

<pre>    my $print_areas = $workbook-&gt;get_print_areas();
</pre>
<p>Each print area is as follows:</p>

<pre>    [ $start_row, $start_col, $end_row, $end_col ]
</pre>
<p>Returns undef if there are no print areas.</p> <h3><b>get_print_titles()</b></h3>
<p>The &quot;get_print_titles()&quot; method returns an array ref of print title hash refs.</p>

<pre>    my $print_titles = $workbook-&gt;get_print_titles();
</pre>
<p>Each print title array ref is as follows:</p>

<pre>    {
        Row    =&gt; [ $start_row, $end_row ],
        Column =&gt; [ $start_col, $end_col ],
    }
</pre>
<p>Returns undef if there are no print titles.</p> <h3><b>using_1904_date()</b></h3>
<p>The &quot;using_1904_date()&quot; method returns true if the Excel file is using the 1904 date epoch instead of the 1900 epoch.</p>

<pre>    my $using_1904_date = $workbook-&gt;using_1904_date();
 The Windows version of Excel generally uses the 1900 epoch while the Mac version of Excel generally uses the 1904 epoch.
</pre>
<p>Returns 0 if the 1900 epoch is in use.</p> <h2>AUTHOR</h2>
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
