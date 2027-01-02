---
title: "Spreadsheet::ParseODS(3)"
name: "spreadsheet-parseods"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parseods/"
description: "Spreadsheet::ParseODS – read SXC and ODS files"
---

<p>Spreadsheet::ParseODS – read SXC and ODS files</p> <h2>SYNOPSIS</h2>
<pre><code>  my $parser = Spreadsheet::ParseODS-&gt;new(
      line_separator =&gt; "\n", # for multiline values
  );
  my $workbook = $parser-&gt;parse("$d/$file");
  my $sheet = $workbook-&gt;worksheet('Sheet1');</code></pre><h2>WARNING</h2>
<p>This module is not yet API-compatible with Spreadsheet::ParseXLSX and Spreadsheet::ParseXLS. Method-level compatibility is planned, but there always be differences in the values returned, for example for the cell types.</p> <h2>METHODS</h2> <h3>&quot;-&gt;new&quot;</h3>
<p><i>Options</i></p>
<ul> <li><b>line_separator</b> - the value to separate multi-line cell values with</li> <li><b>readonly</b> - create the sheet as readonly, sharing Cells between repeated rows. This uses less memory at the cost of not being able to modify the data structure.</li> <li><b>NoTruncate</b> - legacy option not to truncate the sheets by stripping empty columns from the right edge of a sheet. This option will likely be renamed or moved.</li> <li><b>twig</b> - a premade XML::Twig::XPath instance</li>
</ul> <h3>&quot;-&gt;parse( %options )&quot;</h3>
<pre>    my $workbook = Spreadsheet::ParseODS-&gt;new()-&gt;parse( 'example.ods' );
</pre>
<p>Reads the spreadsheet into memory and returns the data as a Spreadsheet::ParseODS::Workbook object.</p>
<p><i>Options</i></p>
<dl> 
<dt>•</dt> 
<dd><b>inputtype</b> - the type of file if passing a filehandle. Can be &quot;ods&quot;, &quot;sxc&quot; , &quot;fods&quot; or &quot;xml&quot;.</dd>
</dl>
<p>This method also takes the same options as the constructor.</p> <h2>REPOSITORY</h2>
<p>The public repository of this module is &lt;https://github.com/Corion/Spreadsheet-ReadSXC&gt;.</p> <h2>SUPPORT</h2>
<p>The public support forum of this module is &lt;https://perlmonks.org/&gt;.</p> <h2>BUG TRACKER</h2>
<p>Please report bugs in this module via the Github bug queue at &lt;https://github.com/Corion/Spreadsheet-ReadSXC/issues&gt;</p> <h2>AUTHOR</h2>
<p>Max Maischein &quot;corion@cpan.org&quot;</p> <h2>CONTRIBUTORS</h2>
<p>H. Merijn Brand &quot;hmbrand@cpan.org&quot; Mohammad S Anwar &quot;manwar@cpan.org&quot;</p> <h2>COPYRIGHT (c)</h2>
<p>Copyright 2019-2024 by Max Maischein &quot;corion@cpan.org&quot;.</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
