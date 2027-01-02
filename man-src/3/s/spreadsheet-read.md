---
title: "Spreadsheet::Read(3)"
name: "spreadsheet-read"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-read/"
description: "Spreadsheet::Read – Read the data from a spreadsheet"
---

<p>Spreadsheet::Read – Read the data from a spreadsheet</p> <h2>SYNOPSIS</h2>
<pre><code> use Spreadsheet::Read;
 my $book  = ReadData ("test.csv", sep =&gt; ";");
 my $book  = ReadData ("test.sxc");
 my $book  = ReadData ("test.ods");
 my $book  = ReadData ("test.xls");
 my $book  = ReadData ("test.xlsx");
 my $book  = ReadData ("test.xlsm");
 my $book  = ReadData ("test.gnumeric");
 my $book  = ReadData ($fh, parser =&gt; "xls");
 Spreadsheet::Read::add ($book, "sheet.csv");
 my $sheet = $book-&gt;[1];             # first datasheet
 my $cell  = $book-&gt;[1]{A3};         # content of field A3 of sheet 1
 my $cell  = $book-&gt;[1]{cell}[1][3]; # same, unformatted
 # OO API
 my $book = Spreadsheet::Read-&gt;new ("file.csv");
 my $sheet = $book-&gt;sheet (1);
 my $cell  = $sheet-&gt;cell ("A3");
 my $cell  = $sheet-&gt;cell (1, 3);
 $book-&gt;add ("test.xls");</code></pre><h2>DESCRIPTION</h2>
<p>Spreadsheet::Read tries to transparently read *any* spreadsheet and return its content in a universal manner independent of the parsing module that does the actual spreadsheet scanning.</p>
<p>The parser has to be available and is not provided by this module.</p> <h3>Supported spreadsheets</h3>
<p><i>OpenOffice and LibreOffice (</i><i>&quot;ODS&quot;</i><i> and </i><i>&quot;SXC&quot;</i><i>)</i></p>
<p>For OpenOffice and/or LibreOffice this module uses Spreadsheet::ParseODS &lt;https://metacpan.org/pod/Spreadsheet::ParseODS&gt; or Spreadsheet::ReadSXC &lt;https://metacpan.org/release/Spreadsheet-ReadSXC&gt;</p>
<p><i>Microsoft Excel (</i><i>&quot;XLSX&quot;</i><i> and </i><i>&quot;XLS&quot;</i><i>)</i></p>
<p>For Microsoft Excel this module uses Spreadsheet::ParseExcel &lt;https://metacpan.org/release/Spreadsheet-ParseExcel&gt;, Spreadsheet::ParseXLSX &lt;https://metacpan.org/release/Spreadsheet-ParseXLSX&gt;, Excel::ValueReader::XLSX &lt;https://metacpan.org/release/Excel-ValueReader-XLSX&gt;, or Spreadsheet::XLSX &lt;https://metacpan.org/release/Spreadsheet-XLSX&gt; (strongly discouraged).</p>
<p><i>CSV (</i><i>&quot;CSV&quot;</i><i>)</i></p>
<p>For CSV this module uses Text::CSV_XS &lt;https://metacpan.org/release/Text-CSV_XS&gt; or Text::CSV_PP &lt;https://metacpan.org/release/Text-CSV&gt;.</p>
<p><i>Gnumeric (</i><i>&quot;gnumeric&quot;</i><i>)</i></p>
<p>For Gnumeric this module uses Spreadsheet::ReadGnumeric &lt;https://metacpan.org/release/Spreadsheet-ReadGnumeric&gt;.</p>
<p><i>SquirrelCalc (</i><i>&quot;sc&quot;</i><i>)</i></p>
<p>For SquirrelCalc there is a very simplistic built-in parser</p> <h3>Data structure</h3>
<p>The data is returned as an array reference:</p>

<pre>  $book = [
      # Entry 0 is the overall control hash
      { sheets  =&gt; 2,
        sheet   =&gt; {
          &quot;Sheet 1&quot; =&gt; 1,
          &quot;Sheet 2&quot; =&gt; 2,
          },
        parsers =&gt; [ {
          type      =&gt; &quot;xls&quot;,
          parser    =&gt; &quot;Spreadsheet::ParseExcel&quot;,
          version   =&gt; 0.59,
          }],
        error   =&gt; undef,
        },
      # Entry 1 is the first sheet
      { parser  =&gt; 0,
        label   =&gt; &quot;Sheet 1&quot;,
        maxrow  =&gt; 2,
        maxcol  =&gt; 4,
        cell    =&gt; [ undef,
          [ undef, 1 ],
          [ undef, undef, undef, undef, undef, &quot;Nugget&quot; ],
          ],
        attr    =&gt; [],
        merged  =&gt; [],
        active  =&gt; 1,
        hidden  =&gt; 0,
        A1      =&gt; 1,
        B5      =&gt; &quot;Nugget&quot;,
        },
      # Entry 2 is the second sheet
      { parser  =&gt; 0,
        label   =&gt; &quot;Sheet 2&quot;,
        :
        :
</pre>
<p>To keep as close contact to spreadsheet users, row and column 1 have index 1 too in the &quot;cell&quot; element of the sheet hash, so cell &quot;A1&quot; is the same as &quot;cell&quot; [1, 1] (column first). To switch between the two, there are helper functions available: &quot;cell2cr ()&quot;, &quot;cr2cell ()&quot;, &quot;col2label ()&quot; and &quot;label2col ()&quot;.</p>
<p>The &quot;cell&quot; hash entry contains unformatted data, while the hash entries with the traditional labels contain the formatted values (if applicable).</p>
<p>The control hash (the first entry in the returned array ref), contains some spreadsheet meta-data. The entry &quot;sheet&quot; is there to be able to find the sheets when accessing them by name:</p>

<pre>  my %sheet2 = %{$book-&gt;[$book-&gt;[0]{sheet}{&quot;Sheet 2&quot;}]};
</pre> <h3>Formatted vs Unformatted</h3>
<p>The difference between formatted and unformatted cells is that the (optional) format is applied to the cell or not. This part is <b>completely</b> implemented on the parser side. Spreadsheet::Read just makes both available if these are supported. Options provide means to disable either. If the parser does not provide formatted cells - like CSV - both values are equal.</p>
<p>To show what this implies:</p>

<pre> use Spreadsheet::Read;
 my $file     = &quot;files/example.xlsx&quot;;
 my $workbook = Spreadsheet::Read-&gt;new ($file);
 my $info     = $workbook-&gt;[0];
 say &quot;Parsed $file with $info-&gt;{parser}-$info-&gt;{version}&quot;;
 my $sheet    = $workbook-&gt;sheet (1);
 say join &quot;\t&quot; =&gt; &quot;Formatted:&quot;,   $sheet-&gt;row     (1);
 say join &quot;\t&quot; =&gt; &quot;Unformatted:&quot;, $sheet-&gt;cellrow (1);
</pre>
<p>Might return very different results depending one the underlying parser (and its version):</p>

<pre> Parsed files/example.xlsx with Spreadsheet::ParseXLSX-0.27
 Formatted:      8-Aug   Foo &amp; Barr &lt; Quux
 Unformatted:    39668   Foo &amp; Barr &lt; Quux
 Parsed files/example.xlsx with Spreadsheet::XLSX-0.15
 Formatted:      39668   Foo &amp;amp; Barr &amp;lt; Quux
 Unformatted:    39668   Foo &amp;amp; Barr &amp;lt; Quux
</pre> <h3>Functions and methods</h3>
<p><i>new</i></p>

<pre> my $book = Spreadsheet::Read-&gt;new (...) or die $@;
</pre>
<p>All options accepted by ReadData are accepted by new.</p>
<p>With no arguments at all, $book will be an object where sheets can be added using &quot;add&quot;</p>

<pre> my $book = Spreadsheet::Read-&gt;new ();
 $book-&gt;add (&quot;file.csv&quot;);
 $book-&gt;add (&quot;file.cslx&quot;);
</pre>
<p><i>ReadData</i></p>

<pre> my $book = ReadData ($source [, option =&gt; value [, ... ]]);
 my $book = ReadData (&quot;file.csv&quot;, sep =&gt; ',', quote =&gt; '&quot;');
 my $book = ReadData (&quot;file.xls&quot;, dtfmt =&gt; &quot;yyyy-mm-dd&quot;);
 my $book = ReadData (&quot;file.ods&quot;);
 my $book = ReadData (&quot;file.sxc&quot;);
 my $book = ReadData (&quot;content.xml&quot;);
 my $book = ReadData ($content);
 my $book = ReadData ($content,  parser =&gt; &quot;xlsx&quot;);
 my $book = ReadData ($fh,       parser =&gt; &quot;xlsx&quot;);
 my $book = ReadData (\$content, parser =&gt; &quot;xlsx&quot;);
</pre>
<p>Tries to convert the given file, string, or stream to the data structure described above.</p>
<p>Processing Excel data from a stream or content is supported through a File::Temp &lt;https://metacpan.org/release/File-Temp&gt; temporary file or IO::Scalar &lt;https://metacpan.org/release/IO-stringy&gt; when available.</p>
<p>Spreadsheet::ReadSXC &lt;https://metacpan.org/release/Spreadsheet-ReadSXC&gt; does preserve sheet order as of version 0.20.</p>
<p>Choosing between $content and &quot;\\$content&quot; (with or without passing the desired &quot;parser&quot; option) may be depending on trial and terror. &quot;ReadData&quot; does try to determine parser type on content if needed, but not all combinations are checked, and not all signatures are builtin.</p>
<p>Currently supported options are:</p>
<dl> 
<dt>parser</dt> 
<dd>Force the data to be parsed by a specific format. Possible values are &quot;csv&quot;, &quot;prl&quot; (or &quot;perl&quot;), &quot;sc&quot; (or &quot;squirrelcalc&quot;), &quot;sxc&quot; (or &quot;oo&quot;, &quot;ods&quot;, &quot;openoffice&quot;, &quot;libreoffice&quot;) &quot;xls&quot; (or &quot;excel&quot;), and &quot;xlsx&quot; (or &quot;excel2007&quot;). <p>When parsing streams, instead of files, it is highly recommended to pass this option.</p> <p>Spreadsheet::Read supports several underlying parsers per spreadsheet type. It will try those from most favored to least favored. When you have a good reason to prefer a different parser, you can set that in environment variables. The other options then will not be tested for:</p>  <pre> env SPREADSHEET_READ_CSV=Text::CSV_PP ...
    </pre> <p>You can also directly pass the required backend, forcing the matching type, but this excludes version checking.</p>  <pre> # Checks for minimal version
 BEGIN { $ENV{SPREADSHEET_READ_CSV} = &quot;Text::CSV_PP&quot; }
 my $book = ReadData (&quot;test.csv&quot;, parser =&gt; &quot;csv&quot;);
 vs
 # NO check for minimal version
 my $book = ReadData (&quot;test.csv&quot;, parser =&gt; &quot;Text::CSV_PP&quot;);
    </pre> </dd> 
<dt>cells</dt> 
<dd>Control the generation of named cells (&quot;&quot;A1&quot;&quot; etc). Default is true.</dd> 
<dt>rc</dt> 
<dd>Control the generation of the {cell}[c][r] entries. Default is true.</dd> 
<dt>attr</dt> 
<dd>Control the generation of the {attr}[c][r] entries. Default is false. See &quot;Cell Attributes&quot; below.</dd> 
<dt>clip</dt> 
<dd>If set, &quot;ReadData&quot; will remove all trailing rows and columns per sheet that have no data, where no data means only undefined or empty cells (after optional stripping). If a sheet has no data at all, the sheet will be skipped entirely when this attribute is true.</dd> 
<dt>trim</dt> 
 
<dt>strip</dt> 
<dd>If set, &quot;ReadData&quot; will remove trailing- and/or leading-whitespace from every field.  <pre>  strip  leading  strailing
  -----  -------  ---------
    0      n/a      n/a
    1     strip     n/a
    2      n/a     strip
    3     strip    strip
    </pre> <p>&quot;trim&quot; and &quot;strip&quot; are aliases. If passed both, &quot;trim&quot; is ignored because of backward compatibility.</p> </dd> 
<dt>transpose</dt> 
 
<dt>pivot</dt> 
<dd>Swap all rows and columns. <p>When a sheet contains data like</p>  <pre>  A1  B1  C1      E1
  A2      C2  D2
  A3  B3  C3  D3  E3
    </pre> <p>using &quot;transpose&quot; or &quot;pivot&quot; will return the sheet data as</p>  <pre>  A1  A2  A3
  B1      B3
  C1  C2  C3
      D2  D3
  E1      E3
    </pre> <p>&quot;transpose&quot; and &quot;pivot&quot; are aliases. If passed both, &quot;transpose&quot; is ignored because of backward compatibility.</p> </dd> 
<dt>sep</dt> 
<dd>Set separator for CSV. Default is comma &quot;,&quot;.</dd> 
<dt>quote</dt> 
<dd>Set quote character for CSV. Default is &quot;&quot;&quot;.</dd> 
<dt>dtfmt</dt> 
<dd>Set the format for MS-Excel date fields that are set to use the default date format. The default format in Excel is &quot;&quot;m-d-yy&quot;&quot;, which is both not year 2000 safe, nor very useful. The default is now &quot;&quot;yyyy-mm-dd&quot;&quot;, which is more ISO-like. <p>Note that date formatting in MS-Excel is not reliable at all, as it will store/replace/change the date field separator in already stored formats if you change your locale settings. So the above mentioned default can be either &quot;&quot;m-d-yy&quot;&quot; OR &quot;&quot;m/d/yy&quot;&quot; depending on what that specific character happened to be at the time the user saved the file.</p> </dd> 
<dt>merge</dt> 
<dd>Copy content to all cells in merged areas. <p>If supported, this will copy formatted and unformatted values from the top-left cell of a merged area to all other cells in the area.</p> </dd> 
<dt>debug</dt> 
<dd>Enable some diagnostic messages to STDERR. <p>The value determines how much diagnostics are dumped (using Data::Peek &lt;https://metacpan.org/release/Data-Peek&gt;). A value of 9 and higher will dump the entire structure from the back-end parser.</p> </dd> 
<dt>passwd</dt> 
<dd>Use this password to decrypt password protected spreadsheet. <p>Currently only supports Excel.</p> </dd>
</dl>
<p>All other attributes/options will be passed to the underlying parser if that parser supports attributes.</p>
<p><i>col2label</i></p>

<pre> my $col_id = col2label ($col);
 my $col_id = $book-&gt;col2label ($col);  # OO
</pre>
<p>&quot;col2label ()&quot; converts a &quot;(column)&quot; (1 based) to the letters used in the traditional cell notation:</p>

<pre>  my $id = col2label ( 4); # $id now &quot;D&quot;
  my $id = col2label (28); # $id now &quot;AB&quot;
</pre>
<p><i>label2col</i></p>

<pre> my $col = label2col ($id);
 my $col = $book-&gt;label2col ($id);  # OO
</pre>
<p>&quot;label2col ()&quot; converts a &quot;(column ID)&quot; to the 1-based numeric equivalent or &quot;undef&quot; on invalid $id.</p>

<pre>  my $c = label2col (&quot;D&quot;);  # $c now 4
  my $c = label2col (&quot;AB&quot;); # $c now 28
</pre>
<p><i>cr2cell</i></p>

<pre> my $cell = cr2cell (col, row);
 my $cell = $book-&gt;cr2cell (col, row);  # OO
</pre>
<p>&quot;cr2cell ()&quot; converts a &quot;(column, row)&quot; pair (1 based) to the traditional cell notation:</p>

<pre>  my $cell = cr2cell ( 4, 14); # $cell now &quot;D14&quot;
  my $cell = cr2cell (28,  4); # $cell now &quot;AB4&quot;
</pre>
<p><i>cell2cr</i></p>

<pre> my ($col, $row) = cell2cr ($cell);
 my ($col, $row) = $book-&gt;cell2cr ($cell);  # OO
</pre>
<p>&quot;cell2cr ()&quot; converts traditional cell notation to a &quot;(column, row)&quot; pair (1 based):</p>

<pre>  my ($col, $row) = cell2cr (&quot;D14&quot;); # returns ( 4, 14)
  my ($col, $row) = cell2cr (&quot;AB4&quot;); # returns (28,  4)
</pre>
<p><i>row</i></p>

<pre> my @row = row ($sheet, $row)
 my @row = Spreadsheet::Read::row ($book-&gt;[1], 3);
 my @row = $book-&gt;row ($sheet, $row); # OO
</pre>
<p>Get full row of formatted values (like &quot;$sheet-&gt;{A3} .. $sheet-&gt;{G3}&quot;)</p>
<p>Note that the indexes in the returned list are 0-based.</p>
<p>&quot;row ()&quot; is not imported by default, so either specify it in the use argument list, or call it fully qualified.</p>
<p>See also the &quot;row ()&quot; method on sheets.</p>
<p><i>cellrow</i></p>

<pre> my @row = cellrow ($sheet, $row);
 my @row = Spreadsheet::Read::cellrow ($book-&gt;[1], 3);
 my @row = $book-&gt;cellrow ($sheet, $row); # OO
</pre>
<p>Get full row of unformatted values (like &quot;$sheet-&gt;{cell}[1][3] .. $sheet-&gt;{cell}[7][3]&quot;)</p>
<p>Note that the indexes in the returned list are 0-based.</p>
<p>&quot;cellrow ()&quot; is not imported by default, so either specify it in the use argument list, or call it fully qualified or as method call.</p>
<p>See also the &quot;cellrow ()&quot; method on sheets.</p>
<p><i>rows</i></p>

<pre> my @rows = rows ($sheet);
 my @rows = Spreadsheet::Read::rows ($book-&gt;[1]);
 my @rows = $book-&gt;rows (1); # OO
</pre>
<p>Convert &quot;{cell}&quot;'s &quot;[column][row]&quot; to a &quot;[row][column]&quot; list.</p>
<p>Note that the indexes in the returned list are 0-based, where the index in the &quot;{cell}&quot; entry is 1-based.</p>
<p>&quot;rows ()&quot; is not imported by default, so either specify it in the use argument list, or call it fully qualified.</p>
<p><i>parses</i></p>

<pre> parses ($format);
 Spreadsheet::Read::parses (&quot;CSV&quot;);
 $book-&gt;parses (&quot;CSV&quot;); # OO
</pre>
<p>&quot;parses ()&quot; returns Spreadsheet::Read's capability to parse the required format or 0 if it does not. &quot;ReadData&quot; will pick its preferred parser for that format unless overruled. See &quot;parser&quot;.</p>
<p>&quot;parses ()&quot; is not imported by default, so either specify it in the use argument list, or call it fully qualified.</p>
<p>If $format is false (&quot;undef&quot;, &quot;&quot;, or 0), &quot;parses ()&quot; will return a sorted list of supported types.</p>

<pre> @my types = parses (&quot;&quot;);   # e.g: csv, ods, sc, sxc, xls, xlsx
</pre>
<p><i>parsers</i></p>

<pre> my @p = parsers ();
</pre>
<p>&quot;parsers ()&quot; returns a list of hashrefs with information about supported parsers, each giving information about the parser, its versions and if it will be used as default parser for the given type, like:</p>

<pre> { ext =&gt; &quot;csv&quot;,            # extension or type
   mod =&gt; &quot;Text::CSV_XS&quot;,   # parser module
   min =&gt; &quot;0.71&quot;,           # module required  version
   vsn =&gt; &quot;1.45&quot;,           # module installed version
   def =&gt; &quot;*&quot;,              # is default for ext
   }
</pre>
<p>As the modules are actually loaded to get their version, do only use this to analyse prerequisites.</p>
<p><i>Version</i></p>

<pre> my $v = Version ()
 my $v = Spreadsheet::Read::Version ()
 my $v = Spreadsheet::Read-&gt;VERSION;
 my $v = $book-&gt;Version (); # OO
</pre>
<p>Returns the current version of Spreadsheet::Read.</p>
<p>&quot;Version ()&quot; is not imported by default, so either specify it in the use argument list, or call it fully qualified.</p>
<p>This function returns exactly the same as &quot;Spreadsheet::Read-&gt;VERSION&quot; returns and is only kept for backward compatibility reasons.</p>
<p><i>sheets</i></p>

<pre> my $sheets = $book-&gt;sheets; # OO
 my @sheets = $book-&gt;sheets; # OO
</pre>
<p>In scalar context return the number of sheets in the book.</p>
<p>In list context return the labels of the sheets in the book. This list only returns known unique labels in sorted order. Sheets could have no label or there can be more sheets with the same label (depends on the spreadsheet format and the parser used).</p>
<p><i>sheet</i></p>

<pre> my $sheet = $book-&gt;sheet (1);     # OO
 my $sheet = $book-&gt;sheet (&quot;Foo&quot;); # OO
</pre>
<p>Return the numbered or named sheet out of the book. Will return &quot;undef&quot; if there is no match. Will not work for sheets <i>named</i> with a number between 1 and the number of sheets in the book.</p>
<p>With named sheets will first try to use the list of sheet-labels as stored in the control structure. If no match is found, it will scan the actual labels of the sheets. In that case, it will return the first matching sheet.</p>
<p>If defined, the returned sheet will be of class &quot;Spreadsheet::Read::Sheet&quot;.</p>
<p><i>add</i></p>

<pre> my $book = ReadData (&quot;file.csv&quot;);
 Spreadsheet::Read::add ($book, &quot;file.xlsx&quot;);
 my $book = Spreadsheet::Read-&gt;new (&quot;file.csv&quot;);
 $book-&gt;add (&quot;file.xlsx&quot;); # OO
</pre> <h3>Methods on sheets</h3>
<p><i>maxcol</i></p>

<pre> my $col = $sheet-&gt;maxcol;
</pre>
<p>Return the index of the last in-use column in the sheet. This index is 1-based.</p>
<p><i>maxrow</i></p>

<pre> my $row = $sheet-&gt;maxrow;
</pre>
<p>Return the index of the last in-use row in the sheet. This index is 1-based.</p>
<p><i>cell</i></p>

<pre> my $cell = $sheet-&gt;cell (&quot;A3&quot;);
 my $cell = $sheet-&gt;cell (1, 3);
</pre>
<p>Return the value for a cell. Using tags will return the formatted value, using column and row will return unformatted value.</p>
<p><i>attr</i></p>

<pre> my $cell = $sheet-&gt;attr (&quot;A3&quot;);
 my $cell = $sheet-&gt;attr (1, 3);
</pre>
<p>Return the attributes of a cell. Only valid if attributes are enabled through option &quot;attr&quot;.</p>
<p><i>col2label</i></p>

<pre> my $col_id = $sheet-&gt;col2label (col);
</pre>
<p>&quot;col2label ()&quot; converts a &quot;(column)&quot; (1 based) to the letters used in the traditional cell notation:</p>

<pre>  my $id = $sheet-&gt;col2label ( 4); # $id now &quot;D&quot;
  my $id = $sheet-&gt;col2label (28); # $id now &quot;AB&quot;
</pre>
<p><i>cr2cell</i></p>

<pre> my $cell = $sheet-&gt;cr2cell (col, row);
</pre>
<p>&quot;cr2cell ()&quot; converts a &quot;(column, row)&quot; pair (1 based) to the traditional cell notation:</p>

<pre>  my $cell = $sheet-&gt;cr2cell ( 4, 14); # $cell now &quot;D14&quot;
  my $cell = $sheet-&gt;cr2cell (28,  4); # $cell now &quot;AB4&quot;
</pre>
<p><i>cell2cr</i></p>

<pre> my ($col, $row) = $sheet-&gt;cell2cr ($cell);
</pre>
<p>&quot;cell2cr ()&quot; converts traditional cell notation to a &quot;(column, row)&quot; pair (1 based):</p>

<pre>  my ($col, $row) = $sheet-&gt;cell2cr (&quot;D14&quot;); # returns ( 4, 14)
  my ($col, $row) = $sheet-&gt;cell2cr (&quot;AB4&quot;); # returns (28,  4)
</pre>
<p><i>col</i></p>

<pre> my @col = $sheet-&gt;column ($col);
</pre>
<p>$col can be numeric (1-based) or traditional.</p>
<p>Get full column of formatted values (like &quot;$sheet-&gt;{C1} .. $sheet-&gt;{C9}&quot;)</p>
<p>Note that the indexes in the returned list are 0-based.</p>
<p><i>cellcolumn</i></p>

<pre> my @col = $sheet-&gt;cellcolumn ($col);
</pre>
<p>$col can be numeric (1-based) or traditional.</p>
<p>Get full column of unformatted values (like &quot;$sheet-&gt;{cell}[3][1] .. $sheet-&gt;{cell}[3][9]&quot;)</p>
<p>Note that the indexes in the returned list are 0-based.</p>
<p><i>row</i></p>

<pre> my @row = $sheet-&gt;row ($row);
</pre>
<p>Get full row of formatted values (like &quot;$sheet-&gt;{A3} .. $sheet-&gt;{G3}&quot;)</p>
<p>Note that the indexes in the returned list are 0-based.</p>
<p><i>cellrow</i></p>

<pre> my @row = $sheet-&gt;cellrow ($row);
</pre>
<p>Get full row of unformatted values (like &quot;$sheet-&gt;{cell}[1][3] .. $sheet-&gt;{cell}[7][3]&quot;)</p>
<p>Note that the indexes in the returned list are 0-based.</p>
<p><i>cellrange</i></p>

<pre> my $arrayref = $sheet-&gt;cellrange (&quot;B3:D5&quot;);
 my $arrayref = $sheet-&gt;cellrange (2, 3, 4, 5);
 my $arrayref = $sheet-&gt;cellrange (-4, -5, -1, -1);
</pre>
<p>Return an arrayref with the selected cells from &quot;$sheet-&gt;{cell}&quot;. When the range is given as (top-left, bottom-right) numeric CR pairs, negative values are allowed (count from rigth/bottom) and automatically clipped to be inside the existing data set.</p>
<p><i>range</i></p>

<pre> my $hashref = $sheet-&gt;range (&quot;B3:D5&quot;);
 my $hashref = $sheet-&gt;range (2, 3, 4, 5);
 my $hashref = $sheet-&gt;range (-4, -5, -1, -1);
</pre>
<p>Return a hashref with all the fields in the given range. When the range is given as (top-left, bottom-right) numeric CR pairs, negative values are allowed (count from rigth/bottom) and automatically clipped to be inside the existing data set.</p>
<p><i>rows</i></p>

<pre> my @rows = $sheet-&gt;rows ();
</pre>
<p>Convert &quot;{cell}&quot;'s &quot;[column][row]&quot; to a &quot;[row][column]&quot; list.</p>
<p>Note that the indexes in the returned list are 0-based, where the index in the &quot;{cell}&quot; entry is 1-based.</p>
<p><i>merged_from</i></p>

<pre> my $top_left = $sheet-&gt;merged_from (&quot;C2&quot;);
 my $top_left = $sheet-&gt;merged_from (3, 2);
</pre>
<p>If the parser supports merged areas, this method will return the label of the top-left cell in the merged area the requested cell is part of.</p>
<p>If the requested ID is valid and withing the sheet cell range, but not part of a merged area, it will return &quot;&quot;.</p>
<p>If the ID is not valid or out of range, it returns &quot;undef&quot;.</p>
<p>See Merged cells for more details.</p>
<p><i>label</i></p>

<pre> my $label = $sheet-&gt;label;
 $sheet-&gt;label (&quot;New sheet label&quot;);
</pre>
<p>Set a new label to a sheet. Note that the index in the control structure will <i>NOT</i> be updated.</p>
<p><i>active</i></p>

<pre> my $sheet_is_active = $sheet-&gt;active;
</pre>
<p>Returns 1 if the selected sheet is active, otherwise returns 0.</p>
<p>Currently only works on XLS (as of Spreadsheed::ParseExcel-0.61). CSV is always active.</p>
<p><i>hidden</i></p>

<pre> my $sheet_is_hidden = $sheet-&gt;hidden;
</pre>
<p>Returns 1 if the selected sheet is hidden, otherwise returns 0.</p>
<p>Fully depends on the backend supporting this. CSV and SC are never hidden.</p> <h3>Using CSV</h3>
<p>In case of CSV parsing, &quot;ReadData&quot; will use the first line of the file to auto-detect the separation character if the first argument is a file and both &quot;sep&quot; and &quot;quote&quot; are not passed as attributes. Text::CSV_XS &lt;https://metacpan.org/release/Text-CSV_XS&gt; (or Text::CSV_PP &lt;https://metacpan.org/release/Text-CSV&gt;) is able to automatically detect and use &quot;\r&quot; line endings.</p>
<p>CSV can parse streams too, but be sure to pass &quot;sep&quot; and/or &quot;quote&quot; if these do not match the default &quot;,&quot; and &quot;&quot;&quot;.</p>
<p>When an error is found in the CSV, it is automatically reported (to STDERR). The structure will store the error in &quot;$ss-&gt;[0]{error}&quot; as anonymous list returned by &quot;$csv-&gt;error_diag&quot; &lt;https://metacpan.org/pod/Text::CSV_XS#error_diag&gt;. See Text::CSV_XS &lt;https://metacpan.org/pod/Text::CSV_XS&gt; for documentation.</p>

<pre> my $ss = ReadData (&quot;bad.csv&quot;);
 $ss-&gt;[0]{error} and say $ss-&gt;[0]{error}[1];
</pre>
<p>As CSV has no sheet labels, the default label for a CSV sheet is its filename. For CSV, this can be overruled using the <i>label</i> attribute:</p>

<pre> my $ss = Spreadsheet::Read-&gt;new (&quot;/some/place/test.csv&quot;, label =&gt; &quot;Test&quot;);
</pre> <h3>Cell Attributes</h3>
<p>If the constructor was called with &quot;attr&quot; having a true value,</p>

<pre> my $book = ReadData (&quot;book.xls&quot;, attr =&gt; 1);
 my $book = Spreadsheet::Read-&gt;new (&quot;book.xlsx&quot;, attr =&gt; 1);
</pre>
<p>effort is made to analyze and store field attributes like this:</p>

<pre>    { label  =&gt; &quot;Sheet 1&quot;,
      maxrow =&gt; 5,
      maxcol =&gt; 2,
      cell   =&gt; [ undef,
        [ undef, 1 ],
        [ undef, undef, undef, undef, undef, &quot;Nugget&quot; ],
        ],
      attr   =&gt; [ undef,
        [ undef, {
          type    =&gt; &quot;numeric&quot;,
          fgcolor =&gt; &quot;#ff0000&quot;,
          bgcolor =&gt; undef,
          font    =&gt; &quot;Arial&quot;,
          size    =&gt; undef,
          format  =&gt; &quot;## ##0.00&quot;,
          halign  =&gt; &quot;right&quot;,
          valign  =&gt; &quot;top&quot;,
          uline   =&gt; 0,
          bold    =&gt; 0,
          italic  =&gt; 0,
          wrap    =&gt; 0,
          merged  =&gt; 0,
          hidden  =&gt; 0,
          locked  =&gt; 0,
          enc     =&gt; &quot;utf-8&quot;,
          }, ],
        [ undef, undef, undef, undef, undef, {
          type    =&gt; &quot;text&quot;,
          fgcolor =&gt; &quot;#e2e2e2&quot;,
          bgcolor =&gt; undef,
          font    =&gt; &quot;Letter Gothic&quot;,
          size    =&gt; 15,
          format  =&gt; undef,
          halign  =&gt; &quot;left&quot;,
          valign  =&gt; &quot;top&quot;,
          uline   =&gt; 0,
          bold    =&gt; 0,
          italic  =&gt; 0,
          wrap    =&gt; 0,
          merged  =&gt; 0,
          hidden  =&gt; 0,
          locked  =&gt; 0,
          enc     =&gt; &quot;iso8859-1&quot;,
          }, ],
        ],
      merged =&gt; [],
      A1     =&gt; 1,
      B5     =&gt; &quot;Nugget&quot;,
      },
</pre>
<p>The entries &quot;maxrow&quot; and &quot;maxcol&quot; are 1-based.</p>
<p>This has now been partially implemented, mainly for Excel, as the other parsers do not (yet) support all of that. YMMV.</p>
<p>If a cell itself is not hidden, but the parser holds the information that either the row or the column (or both) the field is in is hidden, the flag is inherited into the cell attributes.</p>
<p>You can get the attributes of a cell (as a hash-ref) like this:</p>

<pre> my $attr = $book[1]{attr}[1][3];          # Direct structure
 my $attr = $book-&gt;sheet (1)-&gt;attr (1, 3); # Same using OO
 my $attr = $book-&gt;sheet (1)-&gt;attr (&quot;A3&quot;); # Same using OO
</pre>
<p>To get to the &quot;font&quot; attribute, use any of these:</p>

<pre> my $font = $book[1]{attr}[1][3]{font};
 my $font = $book-&gt;sheet (1)-&gt;attr (1, 3)-&gt;{font};
 my $font = $book-&gt;sheet (1)-&gt;attr (&quot;A3&quot;)-&gt;font;
</pre>
<p><i>Merged cells</i></p>
<p>Note that only Spreadsheet::ReadSXC &lt;https://metacpan.org/release/Spreadsheet-ReadSXC&gt; documents the use of merged cells, and not in a way useful for the spreadsheet consumer.</p>
<p>CSV does not support merged cells (though future implementations of CSV for the web might).</p>
<p>The documentation of merged areas in Spreadsheet::ParseExcel &lt;https://metacpan.org/release/Spreadsheet-ParseExcel&gt; and Spreadsheet::ParseXLSX &lt;https://metacpan.org/release/Spreadsheet-ParseXLSX&gt; can be found in Spreadsheet::ParseExcel::Worksheet &lt;https://metacpan.org/pod/Spreadsheet::ParseExcel::Worksheet&gt; and Spreadsheet::ParseExcel::Cell &lt;https://metacpan.org/pod/Spreadsheet::ParseExcel::Cell&gt;.</p>
<p>None of basic Spreadsheet::XLSX &lt;https://metacpan.org/release/Spreadsheet-XLSX&gt;, Spreadsheet::ParseExcel &lt;https://metacpan.org/release/Spreadsheet-ParseExcel&gt;, and Spreadsheet::ParseXLSX &lt;https://metacpan.org/release/Spreadsheet-ParseXLSX&gt; manual pages mention merged cells at all.</p>
<p>This module just tries to return the information in a generic way.</p>
<p>Given this spreadsheet as an example</p>

<pre> merged.xlsx:
     A     B     C
  +-----+-----------+
 1|     | foo       |
  +-----+           +
 2| bar |           |
  |     +-----+-----+
 3|     | urg | orc |
  +-----+-----+-----+
</pre>
<p>the information extracted from that undocumented information is returned in the &quot;merged&quot; entry of the sheet's hash as a list of top-left, bottom-right coordinate pars (col, row, col, row). For given example, that would be:</p>

<pre> $ss-&gt;{merged} = [
    [ 1, 2, 1, 3 ], # A2-A3
    [ 2, 1, 3, 2 ], # B1-C2
    ];
</pre>
<p>To find the label of the top-left cell in a merged area, use the &quot;merged_from&quot; method.</p>

<pre> $ss-&gt;merged_from (&quot;C2&quot;); # will return &quot;B1&quot;
</pre>
<p>When the attributes are also enabled, there is some merge information copied directly from the cell information, but again, that stems from code analysis and not from documentation:</p>

<pre> my $ss = ReadData (&quot;merged.xlsx&quot;, attr =&gt; 1)-&gt;[1];
 foreach my $row (1 .. $ss-&gt;{maxrow}) {
     foreach my $col (1 .. $ss-&gt;{maxcol}) {
         my $cell = cr2cell ($col, $row);
         printf &quot;%s %-3s %s  &quot;, $cell, $ss-&gt;{$cell},
             $ss-&gt;{attr}[$col][$row]{merged};
         }
     print &quot;\n&quot;;
     }
 A1     0  B1 foo 1  C1     1
 A2 bar 1  B2     1  C2     1
 A3     1  B3 urg 0  C3 orc 0
</pre>
<p>In this example, there is no way to see if &quot;B2&quot; is merged to &quot;A2&quot; or to &quot;B1&quot; without analyzing all surrounding cells. This could as well mean &quot;A2:A3&quot;, &quot;B1:C1&quot;, &quot;B2:C2&quot;, as &quot;A2:A3&quot;, &quot;B1:B2&quot;, &quot;C1:C2&quot;, as &quot;A2:A3&quot;, &quot;B1:C2&quot;.</p>
<p>Use the &quot;merged&quot; entry described above to find out what fields are merged to what other fields or use &quot;merge&quot;:</p>

<pre> my $ss = ReadData (&quot;merged.xlsx&quot;, attr =&gt; 1, merge =&gt; 1)-&gt;[1];
 foreach my $row (1 .. $ss-&gt;{maxrow}) {
     foreach my $col (1 .. $ss-&gt;{maxcol}) {
         my $cell = cr2cell ($col, $row);
         printf &quot;%s %-3s %s  &quot;, $cell, $ss-&gt;{$cell},
             $ss-&gt;{attr}[$col][$row]{merged};
         }
     print &quot;\n&quot;;
     }
 A1     0   B1 foo B1  C1 foo B1
 A2 bar A2  B2 foo B1  C2 foo B1
 A3 bar A2  B3 urg 0   C3 orc 0
</pre> <h3>Streams from web-resources</h3>
<p>If you want to stream a web-resource, and the underlying parser supports it, you could use a helper function like this (thanks Corion):</p>

<pre> use HTTP::Tiny;
 use Spreadsheet::Read;
 # Fetch data and return a filehandle to that data
 sub fh_from_url {
     my $url = shift;
     my $ua  = HTTP::Tiny-&gt;new;
     my $res = $ua-&gt;get ($url);
     open my $fh, &quot;&lt;&quot;, \$res-&gt;{content};
     return $fh
     } # fh_from_url
 my $fh = fh_from_url (&quot;http://example.com/example.csv&quot;);
 my $sheet = Spreadsheet::Read-&gt;new ($fh, parser =&gt; &quot;csv&quot;);
</pre> <h2>TOOLS</h2>
<p>This modules comes with a few tools that perform tasks from the FAQ, like &quot;How do I select only column D through F from sheet 2 into a CSV file?&quot;</p>
<p>If the module was installed without the tools, you can find them here: <br/> https://github.com/Tux/Spreadsheet-Read/tree/master/scripts</p> <h3>&quot;xlscat&quot;</h3>
<p>Show (parts of) a spreadsheet in plain text, CSV, or HTML</p>

<pre> usage: xlscat   [-s &lt;sep&gt;] [-L] [-n] [-A] [-u] [Selection] file.xls
                 [-c | -m]                 [-u] [Selection] file.xls
                  -i                            [-S sheets] file.xls
     Generic options:
        -v[#]       Set verbose level (xlscat/xlsgrep)
        -d[#]       Set debug   level (Spreadsheet::Read)
        --list      Show supported spreadsheet formats and exit
        -u          Use unformatted values
        --strip[=#] Strip leading and/or traing spaces of all cells
                    # &amp; 01 = leading, # &amp; 02 = trailing, 3 = default
        --clip=#    Clip cells to max length #
        --noclip    Do not strip empty sheets and
                    trailing empty rows and columns
        --no-empty  Skip empty rows
         --no-nl[=R] Replace all newlines in cells with R (default space)
        -e &lt;enc&gt;    Set encoding for input and output
        -b &lt;enc&gt;    Set encoding for input
        -a &lt;enc&gt;    Set encoding for output
        -U          Set encoding for output to utf-8 (short for -a utf-8)
     Input CSV:
        --in-sep=c  Set input sep_char for CSV (c can be 'TAB')
     Input XLS:
        --dtfmt=fmt Specify the default date format to replace 'm-d-yy'
                    the default replacement is 'yyyy-mm-dd'
        --passwd=pw Specify the password for workbook
                    if pw = -, read password from keyboard
        --formulas  Show the formula instead of the value
     Output Text (default):
        -s &lt;sep&gt;    Use separator &lt;sep&gt;. Default '|', \n allowed
                    Overrules ',' when used with --csv
        -L          Line up the columns
        -B  --box   Like -L but also add outer frame
        -n [skip]   Number lines (prefix with column number)
                    optionally skip &lt;skip&gt; (header) lines
        -A          Show field attributes in ANSI escapes
        -h[#]       Show # header lines
        -D          Dump each record with Data::Peek or Data::Dumper
         --hash     Like -D but as hash with first row as keys
     Output CSV:
        -c          Output CSV, separator = ','
        -m          Output CSV, separator = ';'
     Output Index only:
        -i          Show sheet names and size only
     Output HTML:
        -H          Output HTML
     Selection:
        -S &lt;sheets&gt; Only print sheets &lt;sheets&gt;. 'all' is a valid set
                    Default only prints the first sheet
        -R &lt;rows&gt;   Only print rows    &lt;rows&gt;. Default is 'all'
                    Ranges and lists supported as 2,4-7,8-
                    Trailing - is to end of data
                    Negative rows count from tail -8--2 is allowed
         --head[=n] Alias for -R1..n   where n defaults to 10
         --tail[=n] Alias for -R-n-    where n defaults to 10
        -C &lt;cols&gt;   Only print columns &lt;cols&gt;. Default is 'all'
        -F &lt;flds&gt;   Only fields &lt;flds&gt; e.g. -FA3,B16
     Ordering (column numbers in result set *after* selection):
        --sort=spec Sort output (e.g. --sort=3,2r,5n,1rn+2)
                    +#   - first # lines do not sort (header)
                    #    - order on column # lexical ascending
                    #n   - order on column # numeric ascending
                    #r   - order on column # lexical descending
                    #rn  - order on column # numeric descending
 Examples:
     xlscat   -i foo.xls
     xlscat   --in-sep=: --sort=3n -L /etc/passwd
     xlsgrep  pattern file.ods
</pre> <h3>&quot;xlsgrep&quot;</h3>
<p>Show (parts of) a spreadsheet that match a pattern in plain text, CSV, or HTML</p>

<pre> usage: xlsgrep  [-s &lt;sep&gt;] [-L] [-n] [-A] [-u] [Selection] pattern file.xls
                 [-c | -m]                 [-u] [Selection] pattern file.xls
                  -i                            [-S sheets] pattern file.xls
     Generic options:
        -v[#]       Set verbose level (xlscat/xlsgrep)
        -d[#]       Set debug   level (Spreadsheet::Read)
        --list      Show supported spreadsheet formats and exit
        -u          Use unformatted values
        --strip[=#] Strip leading and/or traing spaces of all cells
                    # &amp; 01 = leading, # &amp; 02 = trailing, 3 = default
        --clip=#    Clip cells to max length #
        --noclip    Do not strip empty sheets and
                    trailing empty rows and columns
        --no-empty  Skip empty rows
         --no-nl[=R] Replace all newlines in cells with R (default space)
        -e &lt;enc&gt;    Set encoding for input and output
        -b &lt;enc&gt;    Set encoding for input
        -a &lt;enc&gt;    Set encoding for output
        -U          Set encoding for output to utf-8 (short for -a utf-8)
     Input CSV:
        --in-sep=c  Set input sep_char for CSV (c can be 'TAB')
     Input XLS:
        --dtfmt=fmt Specify the default date format to replace 'm-d-yy'
                    the default replacement is 'yyyy-mm-dd'
        --passwd=pw Specify the password for workbook
                    if pw = -, read password from keyboard
        --formulas  Show the formula instead of the value
     Output Text (default):
        -s &lt;sep&gt;    Use separator &lt;sep&gt;. Default '|', \n allowed
                    Overrules ',' when used with --csv
        -L          Line up the columns
        -B  --box   Like -L but also add outer frame
        -n [skip]   Number lines (prefix with column number)
                    optionally skip &lt;skip&gt; (header) lines
        -A          Show field attributes in ANSI escapes
        -h[#]       Show # header lines
        -D          Dump each record with Data::Peek or Data::Dumper
         --hash     Like -D but as hash with first row as keys
     Output CSV:
        -c          Output CSV, separator = ','
        -m          Output CSV, separator = ';'
     Grep options:
        -i          Ignore case
        -w          Match whole words only
     Output HTML:
        -H          Output HTML
     Selection:
        -S &lt;sheets&gt; Only print sheets &lt;sheets&gt;. 'all' is a valid set
                    Default only prints the first sheet
        -R &lt;rows&gt;   Only print rows    &lt;rows&gt;. Default is 'all'
                    Ranges and lists supported as 2,4-7,8-
                    Trailing - is to end of data
                    Negative rows count from tail -8--2 is allowed
         --head[=n] Alias for -R1..n   where n defaults to 10
         --tail[=n] Alias for -R-n-    where n defaults to 10
        -C &lt;cols&gt;   Only print columns &lt;cols&gt;. Default is 'all'
        -F &lt;flds&gt;   Only fields &lt;flds&gt; e.g. -FA3,B16
     Ordering (column numbers in result set *after* selection):
        --sort=spec Sort output (e.g. --sort=3,2r,5n,1rn+2)
                    +#   - first # lines do not sort (header)
                    #    - order on column # lexical ascending
                    #n   - order on column # numeric ascending
                    #r   - order on column # lexical descending
                    #rn  - order on column # numeric descending
 Examples:
     xlscat   -i foo.xls
     xlscat   --in-sep=: --sort=3n -L /etc/passwd
     xlsgrep  pattern file.ods
</pre> <h3>&quot;xlsx2csv&quot;</h3>
<p>Convert a spreadsheet to CSV. This is just a small wrapper over &quot;xlscat&quot;.</p>

<pre> usage: xlsx2csv [-A [-N | -J c] | -o file.csv] [-s sep] [-f] [-i] file.xls
        xlsx2csv --help | --man | --info
           --list    List supported spreadsheet formats and exit
     -A    --all     Export all sheets      (filename-sheetname.csv)
     -N    --no-pfx  No filene prefix on -A (sheetname.csv)
     -Z    --zip     Convert sheets to CSV's in ZIP
     -J s  --join=s  Use s to join filename-sheetname (-)
     -o f  --out=f   Set output filename
     -i f  --in=f    Set input  filename
     -f    --force   Force overwrite output if exists
     -s s  --sep=s   Set CSV separator character
 Unless -A is used, all other options are passed on to xlscat
</pre> <h3>&quot;xls2csv&quot;</h3>
<p>Convert a spreadsheet to CSV. This is identical to &quot;xlsx2csv&quot;</p> <h3>&quot;ss2tk&quot;</h3>
<p>Show a spreadsheet in a perl/Tk spreadsheet widget</p>

<pre> usage: ss2tk [options] [X11 options] file.xls [&lt;pattern&gt;]
        -w &lt;width&gt; use &lt;width&gt; as column width
        -L         Add spreadsheet tags to top (A, B, ..Z, AB, ...)
                   and left (1, 2, ...)
        --fs[=7]   Set font size (default 7 if no value)
        --fn=name  Set font Face name (default is DejaVu Sans Mono
                   if font size is given
</pre> <h3>&quot;ssdiff&quot;</h3>
<p>Show the differences between two spreadsheets.</p>

<pre> usage: ssdiff [--verbose[=1]] file.xls file.xlsx
</pre> <h2>Vulnerabilities</h2>
<p>As this is just a wrapper over the actual parsers, it cannot vouch for vulnerabilities in these parsers. We try to keep up with the CVE's as published, and check for weaknesses. For a more thorough report see this security-posting &lt;https://security.metacpan.org/2024/02/10/vulnerable-spreadsheet-parsing-modules.html&gt;.</p>
<p>For vulnerabilities in this module, please read <i>SECURITY.md</i>.</p> <h2>TODO</h2>
<dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>Module Options</dt> 
<dd>New Spreadsheet::Read options are bound to happen. I'm thinking of an option that disables the reading of the data entirely to speed up an index request (how many sheets/fields/columns). See &quot;xlscat -i&quot;.</dd> 
<dt>Parser options</dt> 
<dd>Try to transparently support as many options as the encapsulated modules support regarding (un)formatted values, (date) formats, hidden columns rows or fields etc. These could be implemented like &quot;attr&quot; above but names &quot;meta&quot;, or just be new values in the &quot;attr&quot; hashes.</dd>
</dl> 
<dl> 
<dt>Other parsers</dt> 
<dd>Add support for new(er) parsers for already supported formats, like</dd>
</dl> <dl> 
<dt>Data::XLSX::Parser</dt> 
<dd>Data::XLSX::Parser provides faster way to parse Microsoft Excel's .xlsx files. The implementation of this module is highly inspired from Python's FastXLSX library. <p>This is SAX based parser, so you can parse very large XLSX file with lower memory usage.</p> <p>Last commit 2021-02-16, so I will take PR's but won't do it myself as there seems to be little gain in supporting this.</p> </dd>
</dl> 
<dl> 
<dt>Other spreadsheet formats</dt> 
<dd>I consider adding any spreadsheet interface that offers a usable API. <p>Under investigation:</p> </dd>
</dl> <dl> 
<dt>Kspread (.ksp)</dt> 
<dd>Now knows as Calligra Sheets. <p>I have seen no existing CPAN module yet.</p> <p>It is XML in ZIP</p> </dd>
</dl> 
<dl> 
<dt>Alternative parsers for existing formats</dt> 
<dd>As long as the alternative has a good reason for its existence, and the API of that parser reasonable fits in my approach, I will consider to implement the glue layer, or apply patches to do so as long as these match what <i>CONTRIBUTING.md</i> describes.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Text::CSV_XS, Text::CSV_PP</dt> 
<dd>See Text::CSV_XS &lt;https://metacpan.org/release/Text-CSV_XS&gt; , Text::CSV_PP &lt;https://metacpan.org/release/Text-CSV&gt; , and Text::CSV &lt;https://metacpan.org/release/Text-CSV&gt; documentation. <p>Text::CSV &lt;https://metacpan.org/release/Text-CSV&gt; is a wrapper over Text::CSV_XS (the fast XS version) and/or Text::CSV_PP &lt;https://metacpan.org/release/Text-CSV&gt; (the pure perl version).</p> </dd> 
<dt>Spreadsheet::ParseExcel</dt> 
<dd>Spreadsheet::ParseExcel &lt;https://metacpan.org/release/Spreadsheet-ParseExcel&gt; is the best parser for old-style Microsoft Excel (.xls) files. Most recent commit was Dec 2023. Please use version 0.66 or higher to prevent possible memory bombs.</dd> 
<dt>Spreadsheet::ParseXLSX</dt> 
<dd>Spreadsheet::ParseXLSX &lt;https://metacpan.org/release/Spreadsheet-ParseXLSX&gt; is like Spreadsheet::ParseExcel &lt;https://metacpan.org/release/Spreadsheet-ParseExcel&gt;, but for new Microsoft Excel 2007+ files (.xlsx). They have the same API. <p>This module uses XML::Twig &lt;https://metacpan.org/release/XML-Twig&gt; to parse the internal XML. Most recent commit was in Dec 2023. Please use version 0.29 or higher to prevent possible memory bombs.</p> </dd> 
<dt>Spreadsheet::XLSX</dt> 
<dd>See Spreadsheet::XLSX &lt;https://metacpan.org/release/Spreadsheet-XLSX&gt; documentation. <p>This module is dead and deprecated. It is <b>buggy and unmaintained</b> (Most recent commit was Oct 2014). <i>Please</i> use Spreadsheet::ParseXLSX &lt;https://metacpan.org/release/Spreadsheet-ParseXLSX&gt; instead.</p> </dd> 
<dt>Excel::ValueReader::XLSX</dt> 
<dd>See Excel::ValueReader::XLSX &lt;https://metacpan.org/release/Excel-ValueReader-XLSX&gt; documentation. <p>This module aims at speed-reading ignoring all attributes and formatting.</p> <p>Using this backend does not, and will not, support parsing strings, string-refs, or globs. Only filenames and file handles are supported.</p> </dd> 
<dt>Spreadsheet::ParseODS</dt> 
<dd>Spreadsheet::ParseODS &lt;https://metacpan.org/pod/Spreadsheet::ParseODS&gt; is a parser for OpenOffice/LibreOffice (.sxc and .ods) spreadsheet files. It is the successor of Spreadsheet::ReadSXC &lt;https://metacpan.org/release/Spreadsheet-ReadSXC&gt;.</dd> 
<dt>Spreadsheet::ReadSXC</dt> 
<dd>Spreadsheet::ReadSXC &lt;https://metacpan.org/release/Spreadsheet-ReadSXC&gt; is a parser for OpenOffice/LibreOffice (.sxc and .ods) spreadsheet files.</dd> 
<dt>Spreadsheet::ReadGnumeric</dt> 
<dd>Spreadsheet::ReadGnumeric &lt;https://metacpan.org/release/Spreadsheet-ReadGnumeric&gt; is a parser for Gnumeric &lt;http://www.gnumeric.org/&gt; (.gnumeric) spreadsheet files.</dd> 
<dt>Spreadsheet::BasicRead</dt> 
<dd>See Spreadsheet::BasicRead &lt;https://metacpan.org/release/Spreadsheet-BasicRead&gt; for xlscat-like functionality (Excel only)</dd> 
<dt>Spreadsheet::ConvertAA</dt> 
<dd>See Spreadsheet::ConvertAA &lt;https://metacpan.org/release/Spreadsheet-ConvertAA&gt; for an alternative set of &quot;cell2cr&quot;/&quot;cr2cell&quot; pair.</dd> 
<dt>Spreadsheet::Perl</dt> 
<dd>Spreadsheet::Perl &lt;https://metacpan.org/release/Spreadsheet-Perl&gt; offers a Pure Perl implementation of a spreadsheet engine. Users that want this format to be supported in Spreadsheet::Read are hereby motivated to offer patches. It is not high on my TODO-list.</dd> 
<dt>Spreadsheet::CSV</dt> 
<dd>Spreadsheet::CSV &lt;https://metacpan.org/release/Spreadsheet-CSV&gt; offers the interesting approach of seeing all supported spreadsheet formats as if it were CSV, mimicking the Text::CSV_XS &lt;https://metacpan.org/release/Text-CSV_XS&gt; interface.</dd> 
<dt>xls2csv</dt> 
<dd>xls2csv &lt;https://github.com/Tux/Spreadsheet-Read/blob/master/scripts/xls2csv&gt; offers an alternative for my &quot;xlscat -c&quot;, in the xls2csv tool, but this tool focuses on character encoding transparency, and requires some other modules.</dd>
</dl> <h2>AUTHOR</h2>
<p>H.Merijn Brand &lt;perl5@tux.freedom.nl&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2025 H.Merijn Brand</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
