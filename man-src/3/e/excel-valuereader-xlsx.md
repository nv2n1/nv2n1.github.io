---
title: "Excel::ValueReader::XLSX(3)"
name: "excel-valuereader-xlsx"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-valuereader-xlsx/"
description: "Excel::ValueReader::XLSX – extracting values from Excel workbooks in XLSX format, fast"
---

<p>Excel::ValueReader::XLSX – extracting values from Excel workbooks in XLSX format, fast</p> <h2>SYNOPSIS</h2>
<pre><code>  my $reader = Excel::ValueReader::XLSX-&gt;new(xlsx =&gt; $filename_or_handle);
  # .. or with syntactic sugar :
  my $reader = Excel::ValueReader::XLSX-&gt;new($filename_or_handle);
  # .. or with LibXML backend :
  my $reader = Excel::ValueReader::XLSX-&gt;new(xlsx =&gt; $filename_or_handle,
                                             using =&gt; 'LibXML');
  
  foreach my $sheet_name ($reader-&gt;sheet_names) {
     my $grid = $reader-&gt;values($sheet_name);
     my $n_rows = @$grid;
     print "sheet $sheet_name has $n_rows rows; ",
           "first cell contains : ", $grid-&gt;[0][0];
  }
  
  foreach my $table_name ($reader-&gt;table_names) {
     my ($columns, $records) = $reader-&gt;table($table_name);
     my $n_records           = @$records;
     my $n_columns           = @$columns;
     print "table $table_name has $n_records records and $n_columns columns; ",
           "column 'foo' in first row contains : ", $records-&gt;[0]{foo};
  }
  
  my $first_grid = $reader-&gt;values(1); # the arg can be a sheet index instead of a sheet name
  
  # iterator version of -&gt;values()
  my $iterator = $reader-&gt;ivalues($sheet_name);
  while (my $row = $iterator-&gt;()) { process_row($row) }
  # iterator version of -&gt;table()
  my ($columns, $iterator) = $reader-&gt;itable($table_name);
  while (my $record = $iterator-&gt;()) { process_record($record) }</code></pre><h2>DESCRIPTION</h2> <h3>Purpose</h3>
<p>This module reads the contents of an Excel file in XLSX format. Unlike other modules like Spreadsheet::ParseXLSX or Data::XLSX::Parser, this module has no support for reading formulas, formats or other Excel internal information; all you get are plain values -- but you get them much faster !</p>
<p>Besides, this API has some features not found in concurrent parsers :</p>
<ul> <li>has support for parsing Excel tables</li> <li>iterator methods for getting one row at a time from a worksheet or from a table -- very useful for sparing memory when dealing with large Excel files.</li>
</ul> <h3>Backends</h3>
<p>Two different backends may be used for extracting values :</p>
<dl> 
<dt>Regex</dt> 
<dd>using regular expressions to parse the XML content.</dd> 
<dt>LibXML</dt> 
<dd>using XML::LibXML::Reader to parse the XML content. It is probably safer but two to three times slower than the Regex backend (but still much faster than Spreadsheet::ParseXLSX).</dd>
</dl>
<p>The default is the &quot;Regex&quot; backend.</p> <h3>Sheet numbering</h3>
<p>Although worksheets are usually accessed by name, they may also be accessed by numerical indices, <i>starting at value 1</i>. Some other Perl parsing modules use a different convention, where the first sheet has index 0. Here index 1 was chosen to be consistent with the common API for &quot;collections&quot; in Microsoft Office object model.</p> <h2>NOTE ON ITERATORS</h2>
<p>Methods &quot;ivalues&quot; and &quot;itable&quot; return <i>iterators</i>. Each call to the iterator produces a new data row from the Excel content, until reaching the end of data where the iterator returns &quot;undef&quot;. Following the Iterator::Simple protocol, iterators support three different but semantically equivalent syntaxes :</p>

<pre>  while (my $row = $iterator-&gt;())   { process($row) }
  
  while (my $row = $iterator-&gt;next) { process($row) }
  
  while (&lt;$iterator&gt;)               { process($_) }
</pre>
<p>Working with iterators is especially interesting when dealing with large Excel files, because rows can be processed one at a time instead of being loaded all at once in memory. For example a typical pattern for loading the Excel content into a database would be :</p>

<pre>  my $iter = $valuereader-&gt;ivalues('MySheet');
  my $sth  = $dbh-&gt;prepare(&quot;INSERT INTO MYTABLE(col1, col2, col3) VALUES (?, ?, ?)&quot;);
  while (my $row = $iter-&gt;()) {
    $sth-&gt;execute(@$row);
  }
</pre>
<p>As another example, suppose a large population table, from which we want to produce a list of list of minor girls. This can be done with a combination of iterator operations :</p>

<pre>  use Iterator::Simple       qw/igrep imap/;
  use Iterator::Simple::Util qw/ireduce/;
  my $minor_girls = ireduce {&quot;$a, $b&quot;}                              # successive results joined with &quot;, &quot;
                    imap    {&quot;$_-&gt;{firstname} $_-&gt;{lastname}&quot;}      # produce a flat string from an input record with first/last name
                    igrep   {$_-&gt;{gender} eq 'F' &amp;&amp; $_-&gt;{age} &lt; 18} # filter input records
                            $valuereader-&gt;itable('Population');     # source iterator
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $reader = Excel::ValueReader::XLSX-&gt;new(xlsx  =&gt; $filename_or_handle, %options);
  # .. or with syntactic sugar :
  my $reader = Excel::ValueReader::XLSX-&gt;new($filename_or_handle, %options);
</pre>
<p>The &quot;xlsx&quot; argument is mandatory and points to the &quot;.xlsx&quot; file to be parsed, or to an open filehandle.</p>
<p>Options are :</p>
<dl> 
<dt>&quot;using&quot;</dt> 
<dd>The backend to be used for parsing; default is 'Regex'.</dd> 
<dt>&quot;date_format&quot;, &quot;time_format&quot;, &quot;datetime_format&quot;, &quot;date_formatter&quot;</dt> 
<dd>Parameters for formatting date and time values; these are described in the &quot;DATE AND TIME FORMATS&quot; section below.</dd>
</dl> <h3>sheet_names</h3>
<pre>  my @sheets = $reader-&gt;sheet_names;
</pre>
<p>Returns the list of worksheet names, in the same order as in the Excel file. The first name in the list corresponds to sheet number 1.</p> <h3>active_sheet</h3>
<pre>  my $active_sheet_number = $reader-&gt;active_sheet;
</pre>
<p>Returns the numerical index (starting at 1) of the sheet that was active when the file was last saved. May return &quot;undef&quot;.</p> <h3>values</h3>
<pre>  my ($ref, $grid) = $reader-&gt;values($sheet);
  # or 
  my $grid = $reader-&gt;values($sheet);
</pre>
<p>Returns a pair where</p>
<ul> <li>the first item is a string that describes the range of the sheet, in Excel A1 format (like for example &quot;A1:F12&quot;</li> <li>the second item is a bidimensional array of scalars (in other words, an arrayref of arrayrefs of scalars), corresponding to cell values in the specified worksheet.</li>
</ul>
<p>The $sheet argument can be either a sheet name or a sheet position (starting at 1).</p>
<p>When called in scalar context, this method only returns the grid of values.</p>
<p>Unlike the original Excel cells, positions in the grid are zero-based, so for example the content of cell B3 is in &quot;$grid-&gt;[1][2]&quot;. The grid is sparse : the size of each row depends on the position of the last non-empty cell in that row. Thanks to Perl's auto-vivification mechanism, any attempt to access a non-existent cell will automatically create the corresponding cell within the grid. The number of rows and columns in the grid can be computed like this :</p>

<pre>  my $nb_rows = @$grid;
  my $nb_cols = max map {scalar @$_} @$grid; # must import List::Util::max
</pre>
<p>Alternatively, these numbers can also be obtained through the &quot;range_from_ref&quot; method.</p> <h3>ivalues</h3>
<pre>  my ($ref, $iterator) = $reader-&gt;ivalues($sheet);
  # or 
  my $iterator = $reader-&gt;ivalues($sheet);
  
  while (my $row = $iterator-&gt;()) {
    say join &quot;, &quot;, @$row;
  }
</pre>
<p>Like the &quot;values&quot; method, except that it returns an iterator instead of a fully populated data grid. Data rows are retrieved through successive calls to the iterator.</p> <h3>table_names</h3>
<pre>  my @table_names = $reader-&gt;table_names;
</pre>
<p>Returns the list of names of tables registered in this workbook.</p> <h3>table</h3>
<pre>  my $rows             = $reader-&gt;table(name =&gt; $table_name);  # or just : $reader-&gt;table($table_name)
  # or
  my ($columns, $rows) = $reader-&gt;table(name =&gt; $table_name);
  # or
  my ($columns, $rows) = $reader-&gt;table(sheet =&gt; $sheet [, ref          =&gt; $ref] 
                                                        [, columns      =&gt; \@columns]
                                                        [, no_headers   =&gt; 1]
                                                        [, with_totals  =&gt; 1]
                                                        [, want_records =&gt; 0]
                                       );
</pre>
<p>In its simplest form, this method returns the content of an Excel table referenced by its table name (in Excel, the table name appears and can be modified through the ribbon tab entry &quot;Table tools / Design&quot;). The table name is passed either through the named argument &quot;name&quot;, or positionally as unique argument to the method.</p>
<p>In list context, the method returns a pair, where the first element is an arrayref of column names, and the second element is an arrayref of rows. In scalar context, the method just returns the arrayref of rows.</p>
<p>Rows are normally returned as hashrefs, where keys of the hashes correspond to column names in the table. Under option &quot;want_records =&gt; 0&gt;&gt;, rows are returned as arrayrefs, and it is up to the client to make the correspondance with column names in $columns.&quot;</p>
<p>Instead of specifying a table name, it is also possible to give a sheet name or sheet number. By default, this considers the whole sheet content as a single table, where column names are on the first row. However, additional arguments can be supplied to change the default behaviour :</p>
<dl> 
<dt>ref</dt> 
<dd>a specific range of cells within the sheet that contain the table rows and columns. The range must be expressed using traditional Excel notation, like for example &quot;C9:E23&quot; (columns 3 to 5, rows 9 to 23).</dd> 
<dt>columns</dt> 
<dd>an arrayref containing the list of column names. If absent, column names will be taken from the first row in the table.</dd> 
<dt>no_headers</dt> 
<dd>if true, the first row in the table will be treated as a regular data row, instead of being treated as a list of column names. In that case, since column names cannot be inferred from cell values in the first row, the &quot;columns&quot; argument to the method must be present.</dd> 
<dt>with_totals</dt> 
<dd>For tables that have a &quot;totals&quot; row (turned on by a specific checkbox in the Excel ribbon), this row is normally not included in the result. To include it as a final row, pass a true value to the &quot;with_totals&quot; option.</dd>
</dl> <h2>AUXILIARY METHODS</h2> <h3>A1_to_num</h3>
<pre>  my $col_num = $reader-&gt;A1_to_num('A');    #   1
     $col_num = $reader-&gt;A1_to_num('AZ');   #  52
     $col_num = $reader-&gt;A1_to_num('AA');   #  26
     $col_num = $reader-&gt;A1_to_num('ABC');  # 731
</pre>
<p>Converts a column expressed as a sequence of capital letters (in Excel's &quot;A1&quot; notation) into the corresponding numeric value.</p>
<p>The module also has a global hash $Excel::ValueReader::XLSX::A1_to_num_memoized where results from such conversions are memoized.</p> <h3>range_from_ref</h3>
<pre>  my ($col1, $row1, $col2, $row2) = $reader-&gt;range_from_ref(&quot;C4:BB123&quot;);
</pre>
<p>Returns the coordinates of the topleft and bottomright cells corresponding to a given Excel range.</p> <h3>table_info</h3>
<pre>  my $info = $reader-&gt;table_info-&gt;{$table_name};
</pre>
<p>Returns information about an Excel table in the form of a hashref with keys</p>
<dl> 
<dt>name</dt> 
<dd>the name of the table</dd> 
<dt>ref</dt> 
<dd>the range of the table, in Excel notation (e.g &quot;G6:Z44&quot;)</dd> 
<dt>columns</dt> 
<dd>an arrayref of column names</dd> 
<dt>id</dt> 
<dd>numerical id of the table</dd> 
<dt>sheet</dt> 
<dd>numerical id of the sheet to which the table belongs</dd> 
<dt>no_headers</dt> 
<dd>boolean flag corresponding to the negation of the checkbox &quot;Headers row&quot; in Excel. By default tables have a header row, both in Excel and in this module.</dd> 
<dt>has_totals</dt> 
<dd>boolean flag corresponding to the checkbox &quot;Totals row&quot; in Excel. By default tables have no totals row, both in Excel and in this module.</dd>
</dl> <h3>formatted_date</h3>
<pre>  my $date = $reader-&gt;formatted_date($numeric_date, $excel_date_format);
</pre>
<p>Given a numeric date, this method returns a string date formatted according to the <i>date formatter</i> routine explained in the next section. The $excel_date_format argument should be the Excel format string for that specific cell; it is used only for for deciding if the numeric value should be presented as a date, as a time, or both. Optionally, a custom date formatter callback could be passed as third argument.</p> <h2>DATE AND TIME FORMATS</h2> <h3>Date and time handling</h3>
<p>In Excel, date and times values are stored as numeric values, where the integer part represents the date, and the fractional part represents the time. What distinguishes such numbers from ordinary numbers is the <i>numeric format</i> applied to the cells where they appear.</p>
<p>Numeric formats in Excel are complex to reproduce, in particular because they are locale-dependent; therefore the present module does not attempt to faithfully interpret Excel formats. It just infers from formats which cells should be presented as date and/or time values. All such values are then presented through the same <i>date_formatter</i> routine. The default formatter is based on &quot;strftime&quot; in POSIX; other behaviours may be specified through the &quot;date_formatter&quot; parameter (explained below).</p> <h3>Parameters for the default strftime formatter</h3>
<p>When using the default strftime formatter, the following parameters may be passed to the constructor :</p>
<dl> 
<dt>date_format</dt> 
<dd>The &quot;strftime&quot; in POSIX format for representing dates. The default is &quot;%d.%m.%Y&quot;.</dd> 
<dt>time_format</dt> 
<dd>The &quot;strftime&quot; in POSIX format for representing times. The default is &quot;%H:%M:%S&quot;.</dd> 
<dt>datetime_format</dt> 
<dd>The &quot;strftime&quot; in POSIX format for representing date and time together. The default is the concatenation of &quot;date_format&quot; and &quot;time_format&quot;, with a space in between.</dd>
</dl> <h3>Writing a custom formatter</h3>
<p>A custom algorithm for date formatting can be specified as a parameter to the constructor</p>

<pre>  my $reader = Excel::ValueReader::XLSX-&gt;new(xlsx           =&gt; $filename,
                                             date_formatter =&gt; sub {...});
</pre>
<p>If this parameter is &quot;undef&quot;, date formatting is canceled and therefore date and time values will be presented as plain numbers.</p>
<p>If not &quot;undef&quot;, the date formatting routine will we called as :</p>

<pre>  $date_formater-&gt;($excel_date_format, $year, $month, $day, $hour, $minute, $second, $millisecond);
</pre>
<p>where</p>
<ul> <li>$excel_date_format is the Excel numbering format associated to that cell, like for example &quot;mm-dd-yy&quot; or &quot;h:mm:ss AM/PM&quot;. See the Excel documentation for the syntax description. This is useful to decide if the value should be presented as a date, a time, or both. The present module uses a simple heuristic : if the format contains &quot;d&quot; or &quot;y&quot;, it should be presented as a date; if the format contains &quot;h&quot; or &quot;s&quot;, it should be presented as a time. The letter &quot;m&quot; is not taken into consideration because it is ambiguous : depending on the position in the format string, it may represent either a &quot;month&quot; or a &quot;minute&quot;.</li> <li>&quot;year&quot; is the full year, such as 1993 or 2021. The date system of the Excel file (either 1900 or 1904, see &lt;https://support.microsoft.com/en-us/office/date-systems-in-excel-e7fe7167-48a9-4b96-bb53-5612a800b487&gt;) is properly taken into account. Excel has no support for dates prior to 1900 or 1904, so the &quot;year&quot; component will always be above this value.</li> <li>&quot;month&quot; is the numeric value of the month, starting at 1</li> <li>&quot;day&quot; is the numeric value of the day in month, starting at 1</li> <li>$hour, $minute, $second, $millisecond obviously contain the corresponding numeric values.</li>
</ul> <h2>CAVEATS</h2>
<ul> <li>This module was optimized for speed, not for completeness of OOXML-SpreadsheetML support; so there may be some edge cases where the output is incorrect with respect to the original Excel data.</li> <li>Embedded newline characters in strings are stored in Excel as &quot;\r\n&quot;, following the old Windows convention. When retrieved through the &quot;Regex&quot; backend, the result contains the original &quot;\r&quot; and &quot;\n&quot; characters; but when retrieved through the &quot;LibXML&quot; backend, &quot;\r&quot; are silently removed by the &quot;XML::LibXML&quot; package.</li>
</ul> <h2>SEE ALSO</h2>
<p>The official reference for OOXML-SpreadsheetML format is in &lt;https://www.ecma-international.org/publications/standards/Ecma-376.htm&gt;.</p>
<p>Introductory material on XLSX file structure can be found at &lt;http://officeopenxml.com/anatomyofOOXML-xlsx.php&gt;.</p>
<p>Concurrent modules Spreadsheet::ParseXLSX or Data::XLSX::Parser.</p>
<p>Another unpublished but working module for parsing Excel files in Perl can be found at &lt;https://github.com/jmcnamara/excel-reader-xlsx&gt;. Some test cases were borrowed from that distribution.</p>
<p>Conversions from and to Excel internal date format can also be performed through the DateTime::Format::Excel module.</p> <h2>BENCHMARKS</h2>
<p>Below are some comparative figures. The task computed here was to read a large Excel file with 800131 rows of 7 columns, and report the total number of rows. Reported figures are in seconds.</p>

<pre>  Spreadsheet::ParseXLSX                     1272 elapsed, 870 cpu, 4 system
  Data::XLSX::Parser                          125 elapsed, 107 cpu, 1 system
  Excel::ValueReader::XLSX::Regex              40 elapsed,  32 cpu, 0 system
  Excel::ValueReader::XLSX::Regex, iterator    34 elapsed,  30 cpu, 0 system
  Excel::ValueReader::XLSX::LibXML            101 elapsed,  83 cpu, 0 system
  Excel::ValueReader::XLSX::LibXML, iterator   91 elapsed,  80 cpu, 0 system
</pre> <h2>ACKNOWLEDGMENTS</h2>
<ul> <li>David Flink signaled (and fixed) a bug about strings with embedded newline characters, and signaled that the 'r' attribute in cells is optional.</li> <li>Ulibuck signaled bugs several minor bugs on the LibXML backend.</li> <li>H.Merijn Brand suggested additions to the API and several improvements to the code source.</li> <li>Ephraim Stevens signaled a bug in the <b>table()</b> method with 'ref' param.</li>
</ul> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami at cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2020-2025 by Laurent Dami.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 555:</dt> 
<dd>Unterminated C&lt; ... &gt; sequence</dd>
</dl>
