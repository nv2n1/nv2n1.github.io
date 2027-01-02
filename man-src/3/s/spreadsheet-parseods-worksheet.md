---
title: "Spreadsheet::ParseODS::Worksheet(3)"
name: "spreadsheet-parseods-worksheet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseods-worksheet/"
description: "Spreadsheet::ParseODS::Worksheet – a sheet in a workbook"
---

<p>Spreadsheet::ParseODS::Worksheet – a sheet in a workbook</p> <h3>get_print_areas()</h3>
<pre>    my $print_areas = $worksheet-&gt;get_print_areas();
    # [ [$start_row, $start_col, $end_row, $end_col], ... ]
</pre>
<p>The &quot;-&gt;get_print_areas()&quot; method returns the print areas of the sheet as an arrayref.</p>
<p>Returns undef if there are no print areas.</p>
