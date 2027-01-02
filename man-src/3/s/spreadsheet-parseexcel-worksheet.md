---
title: "Spreadsheet::ParseExcel::Worksheet(3)"
name: "spreadsheet-parseexcel-worksheet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseexcel-worksheet/"
description: "Spreadsheet::ParseExcel::Worksheet – A class for Worksheets."
---

<h3><b>get_tab_color()</b></h3>
<p>Return color index of tab, or undef if not set.</p> <h3><b>is_sheet_hidden()</b></h3>
<p>Return true if sheet is hidden</p> <h3>is_row_hidden($row)</h3>
<p>In scalar context, return true if $row is hidden In array context, return an array whose elements are true if the corresponding row is hidden.</p> <h3>is_col_hidden($col)</h3>
<p>In scalar context, return true if $col is hidden In array context, return an array whose elements are true if the corresponding column is hidden.</p> <h2>NAME</h2>
<p>Spreadsheet::ParseExcel::Worksheet - A class for Worksheets.</p> <h2>SYNOPSIS</h2>
<pre><code>See the documentation for Spreadsheet::ParseExcel.</code></pre><h2>DESCRIPTION</h2>
<p>This module is used in conjunction with Spreadsheet::ParseExcel. See the documentation for Spreadsheet::ParseExcel.</p> <h2>Methods</h2>
<p>The &quot;Spreadsheet::ParseExcel::Worksheet&quot; class encapsulates the properties of an Excel worksheet. It has the following methods:</p>

<pre>    $worksheet-&gt;get_cell()
    $worksheet-&gt;row_range()
    $worksheet-&gt;col_range()
    $worksheet-&gt;get_name()
    $worksheet-&gt;get_h_pagebreaks()
    $worksheet-&gt;get_v_pagebreaks()
    $worksheet-&gt;get_merged_areas()
    $worksheet-&gt;get_row_heights()
    $worksheet-&gt;get_col_widths()
    $worksheet-&gt;get_default_row_height()
    $worksheet-&gt;get_default_col_width()
    $worksheet-&gt;get_header()
    $worksheet-&gt;get_footer()
    $worksheet-&gt;get_margin_left()
    $worksheet-&gt;get_margin_right()
    $worksheet-&gt;get_margin_top()
    $worksheet-&gt;get_margin_bottom()
    $worksheet-&gt;get_margin_header()
    $worksheet-&gt;get_margin_footer()
    $worksheet-&gt;get_paper()
    $worksheet-&gt;get_start_page()
    $worksheet-&gt;get_print_order()
    $worksheet-&gt;get_print_scale()
    $worksheet-&gt;get_fit_to_pages()
    $worksheet-&gt;is_portrait()
    $worksheet-&gt;is_centered_horizontally()
    $worksheet-&gt;is_centered_vertically()
    $worksheet-&gt;is_print_gridlines()
    $worksheet-&gt;is_print_row_col_headers()
    $worksheet-&gt;is_print_black_and_white()
    $worksheet-&gt;is_print_draft()
    $worksheet-&gt;is_print_comments()
</pre> <h3>get_cell($row, $col)</h3>
<p>Return the &quot;Cell&quot; object at row $row and column $col if it is defined. Otherwise returns undef.</p>

<pre>    my $cell = $worksheet-&gt;get_cell($row, $col);
</pre> <h3><b>row_range()</b></h3>
<p>Returns a two-element list &quot;($min, $max)&quot; containing the minimum and maximum defined rows in the worksheet. If there is no row defined $max is smaller than $min.</p>

<pre>    my ( $row_min, $row_max ) = $worksheet-&gt;row_range();
</pre> <h3><b>col_range()</b></h3>
<p>Returns a two-element list &quot;($min, $max)&quot; containing the minimum and maximum of defined columns in the worksheet. If there is no column defined $max is smaller than $min.</p>

<pre>    my ( $col_min, $col_max ) = $worksheet-&gt;col_range();
</pre> <h3><b>get_name()</b></h3>
<p>The &quot;get_name()&quot; method returns the name of the worksheet.</p>

<pre>    my $name = $worksheet-&gt;get_name();
</pre> <h3><b>get_h_pagebreaks()</b></h3>
<p>The &quot;get_h_pagebreaks()&quot; method returns an array ref of row numbers where a horizontal page break occurs.</p>

<pre>    my $h_pagebreaks = $worksheet-&gt;get_h_pagebreaks();
</pre>
<p>Returns &quot;undef&quot; if there are no pagebreaks.</p> <h3><b>get_v_pagebreaks()</b></h3>
<p>The &quot;get_v_pagebreaks()&quot; method returns an array ref of column numbers where a vertical page break occurs.</p>

<pre>    my $v_pagebreaks = $worksheet-&gt;get_v_pagebreaks();
</pre>
<p>Returns &quot;undef&quot; if there are no pagebreaks.</p> <h3><b>get_merged_areas()</b></h3>
<p>The &quot;get_merged_areas()&quot; method returns an array ref of cells that are merged.</p>

<pre>    my $merged_areas = $worksheet-&gt;get_merged_areas();
</pre>
<p>Each merged area is represented as follows:</p>

<pre>    [ $start_row, $start_col, $end_row, $end_col]
</pre>
<p>Returns &quot;undef&quot; if there are no merged areas.</p> <h3><b>get_row_heights()</b></h3>
<p>The &quot;get_row_heights()&quot; method returns an array_ref of row heights in scalar context, and an array in list context.</p>

<pre>    my $row_heights = $worksheet-&gt;get_row_heights();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_col_widths()</b></h3>
<p>The &quot;get_col_widths()&quot; method returns an array_ref of column widths in scalar context, and an array in list context.</p>

<pre>    my $col_widths = $worksheet-&gt;get_col_widths();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_default_row_height()</b></h3>
<p>The &quot;get_default_row_height()&quot; method returns the default row height for the worksheet. Generally 12.75.</p>

<pre>    my $default_row_height = $worksheet-&gt;get_default_row_height();
</pre> <h3><b>get_default_col_width()</b></h3>
<p>The &quot;get_default_col_width()&quot; method returns the default column width for the worksheet. Generally 8.43.</p>

<pre>    my $default_col_width = $worksheet-&gt;get_default_col_width();
</pre> <h3><b>get_header()</b></h3>
<p>The &quot;get_header()&quot; method returns the worksheet header string. This string can contain control codes for alignment and font properties. Refer to the Excel on-line help on headers and footers or to the Spreadsheet::WriteExcel documentation for <b>set_header()</b>.</p>

<pre>    my $header = $worksheet-&gt;get_header();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_footer()</b></h3>
<p>The &quot;get_footer()&quot; method returns the worksheet footer string. This string can contain control codes for alignment and font properties. Refer to the Excel on-line help on headers and footers or to the Spreadsheet::WriteExcel documentation for <b>set_header()</b>.</p>

<pre>    my $footer = $worksheet-&gt;get_footer();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_margin_left()</b></h3>
<p>The &quot;get_margin_left()&quot; method returns the left margin of the worksheet in inches.</p>

<pre>    my $margin_left = $worksheet-&gt;get_margin_left();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_margin_right()</b></h3>
<p>The &quot;get_margin_right()&quot; method returns the right margin of the worksheet in inches.</p>

<pre>    my $margin_right = $worksheet-&gt;get_margin_right();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_margin_top()</b></h3>
<p>The &quot;get_margin_top()&quot; method returns the top margin of the worksheet in inches.</p>

<pre>    my $margin_top = $worksheet-&gt;get_margin_top();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_margin_bottom()</b></h3>
<p>The &quot;get_margin_bottom()&quot; method returns the bottom margin of the worksheet in inches.</p>

<pre>    my $margin_bottom = $worksheet-&gt;get_margin_bottom();
</pre>
<p>Returns &quot;undef&quot; if the property isn't set.</p> <h3><b>get_margin_header()</b></h3>
<p>The &quot;get_margin_header()&quot; method returns the header margin of the worksheet in inches.</p>

<pre>    my $margin_header = $worksheet-&gt;get_margin_header();
</pre>
<p>Returns a default value of 0.5 if not set.</p> <h3><b>get_margin_footer()</b></h3>
<p>The &quot;get_margin_footer()&quot; method returns the footer margin of the worksheet in inches.</p>

<pre>    my $margin_footer = $worksheet-&gt;get_margin_footer();
</pre>
<p>Returns a default value of 0.5 if not set.</p> <h3><b>get_paper()</b></h3>
<p>The &quot;get_paper()&quot; method returns the printer paper size.</p>

<pre>    my $paper = $worksheet-&gt;get_paper();
</pre>
<p>The value corresponds to the formats shown below:</p>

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
     256    User defined
</pre>
<p>The two most common paper sizes are &quot;1 = &quot;US Letter&quot;&quot; and &quot;9 = A4&quot;. Returns 9 by default.</p> <h3><b>get_start_page()</b></h3>
<p>The &quot;get_start_page()&quot; method returns the page number that printing will start from.</p>

<pre>    my $start_page = $worksheet-&gt;get_start_page();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>get_print_order()</b></h3>
<p>The &quot;get_print_order()&quot; method returns 0 if the worksheet print &quot;page order&quot; is &quot;Down then over&quot; (the default) or 1 if it is &quot;Over then down&quot;.</p>

<pre>    my $print_order = $worksheet-&gt;get_print_order();
</pre> <h3><b>get_print_scale()</b></h3>
<p>The &quot;get_print_scale()&quot; method returns the workbook scale for printing. The print scale factor can be in the range 10 .. 400.</p>

<pre>    my $print_scale = $worksheet-&gt;get_print_scale();
</pre>
<p>Returns 100 by default.</p> <h3><b>get_fit_to_pages()</b></h3>
<p>The &quot;get_fit_to_pages()&quot; method returns the number of pages wide and high that the printed worksheet page will fit to.</p>

<pre>    my ($pages_wide, $pages_high) = $worksheet-&gt;get_fit_to_pages();
</pre>
<p>Returns (0, 0) if the property isn't set.</p> <h3><b>is_portrait()</b></h3>
<p>The &quot;is_portrait()&quot; method returns true if the worksheet has been set for printing in portrait mode.</p>

<pre>    my $is_portrait = $worksheet-&gt;is_portrait();
</pre>
<p>Returns 0 if the worksheet has been set for printing in horizontal mode.</p> <h3><b>is_centered_horizontally()</b></h3>
<p>The &quot;is_centered_horizontally()&quot; method returns true if the worksheet has been centered horizontally for printing.</p>

<pre>    my $is_centered_horizontally = $worksheet-&gt;is_centered_horizontally();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>is_centered_vertically()</b></h3>
<p>The &quot;is_centered_vertically()&quot; method returns true if the worksheet has been centered vertically for printing.</p>

<pre>    my $is_centered_vertically = $worksheet-&gt;is_centered_vertically();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>is_print_gridlines()</b></h3>
<p>The &quot;is_print_gridlines()&quot; method returns true if the worksheet print &quot;gridlines&quot; option is turned on.</p>

<pre>    my $is_print_gridlines = $worksheet-&gt;is_print_gridlines();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>is_print_row_col_headers()</b></h3>
<p>The &quot;is_print_row_col_headers()&quot; method returns true if the worksheet print &quot;row and column headings&quot; option is turned on.</p>

<pre>    my $is_print_row_col_headers = $worksheet-&gt;is_print_row_col_headers();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>is_print_black_and_white()</b></h3>
<p>The &quot;is_print_black_and_white()&quot; method returns true if the worksheet print &quot;black and white&quot; option is turned on.</p>

<pre>    my $is_print_black_and_white = $worksheet-&gt;is_print_black_and_white();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>is_print_draft()</b></h3>
<p>The &quot;is_print_draft()&quot; method returns true if the worksheet print &quot;draft&quot; option is turned on.</p>

<pre>    my $is_print_draft = $worksheet-&gt;is_print_draft();
</pre>
<p>Returns 0 if the property isn't set.</p> <h3><b>is_print_comments()</b></h3>
<p>The &quot;is_print_comments()&quot; method returns true if the worksheet print &quot;comments&quot; option is turned on.</p>

<pre>    my $is_print_comments = $worksheet-&gt;is_print_comments();
</pre>
<p>Returns 0 if the property isn't set.</p> <h2>AUTHOR</h2>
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
