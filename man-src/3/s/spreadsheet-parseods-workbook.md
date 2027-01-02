---
title: "Spreadsheet::ParseODS::Workbook(3)"
name: "spreadsheet-parseods-workbook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseods-workbook/"
description: "Spreadsheet::ParseODS::Workbook – a workbook"
---

<p>Spreadsheet::ParseODS::Workbook – a workbook</p> <h3>&quot;-&gt;filename&quot;</h3>
<pre>  print $workbook-&gt;filename;
</pre>
<p>The name of the file if applicable.</p> <h3>&quot;-&gt;table_styles&quot;</h3>
<p>The styles that identify whether a table is hidden, and other styles</p> <h3>&quot;-&gt;get_print_areas()&quot;</h3>
<pre>    my $print_areas = $workbook-&gt;get_print_areas();
    # [[ [$start_row, $start_col, $end_row, $end_col], ... ]]
</pre>
<p>The &quot;-&gt;get_print_areas()&quot; method returns the print areas of each sheet as an arrayref of arrayrefs. If a sheet has no print area, &quot;undef&quot; is returned for its print area.</p> <h3>&quot;-&gt;get_active_sheet()&quot;</h3>
<pre>    my $sheet = $workbook-&gt;get_active_sheet();
    if( !$sheet ) {
        # If there is no defined active worksheet, take the first:
        ($sheet) = $workbook-&gt;worksheets();
    };
</pre>
<p>Returns the active worksheet, or if there is no such sheet, returns &quot;undef&quot;.</p> <h3>&quot;-&gt;worksheets()&quot;</h3>
<pre>    my @sheets = $workbook-&gt;worksheets;
</pre>
<p>Returns the list of worksheets as Spreadsheet::ParseODS::Worksheet objects.</p> <h3>&quot;-&gt;worksheet($name)&quot;</h3>
<pre>    my $sheet1 = $workbook-&gt;worksheet('Sheet 1');
</pre>
<p>Returns the worksheet with the given name, or if no such worksheet exists, returns &quot;undef&quot;.</p>
