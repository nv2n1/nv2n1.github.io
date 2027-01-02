---
title: "Spreadsheet::ParseXLSX::Cell(3)"
name: "spreadsheet-parsexlsx-cell"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parsexlsx-cell/"
description: "Spreadsheet::ParseXLSX::Cell – wrapper class around Spreadsheet::ParseExcel::Cell"
---

<p>Spreadsheet::ParseXLSX::Cell – wrapper class around Spreadsheet::ParseExcel::Cell</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Spreadsheet::ParseXLSX::Cell;
  my $cell = Spreadsheet::ParseXLSX::Cell-&gt;new(
    Sheet =&gt; $sheet,
    Row =&gt; $row,
    Col =&gt; $row,
    ...
  );
  my $isMerged = $cell-&gt;is_merged();
  # see Spreadsheet::ParseExcel::Cell for further documentation</code></pre><h2>METHODS</h2> <h3>is_merged($sheet, $row, $col)</h3>
<p>Returns true if the cell is merged being part of the given sheet, located at the given row and column. Returns undef if the current cell is not connected to any sheet:</p>
<p>$sheet defaults to the cell's &quot;{Sheet}&quot; property, $row to &quot;{Row}&quot; and $col to the &quot;{Col}&quot;.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2026 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
