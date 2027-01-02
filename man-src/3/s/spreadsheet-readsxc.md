---
title: "Spreadsheet::ReadSXC(3)"
name: "spreadsheet-readsxc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-readsxc/"
description: "Spreadsheet::ReadSXC – Extract OpenOffice 1.x spreadsheet data"
---

<p>Spreadsheet::ReadSXC – Extract OpenOffice 1.x spreadsheet data</p> <h2>NOTICE</h2>
<p>This is a legacy API wrapper. Most likely you want to look at Spreadsheet::ParseODS, which implements an API more compatible with Spreadsheet::ParseXLSX. That module is also the backend for this API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Spreadsheet::ReadSXC qw(read_sxc);
  my $workbook_ref = read_sxc("/path/to/file.sxc");
  # Alternatively, unpack the .sxc file yourself and pass content.xml
  use Spreadsheet::ReadSXC qw(read_xml_file);
  my $workbook_ref = read_xml_file("/path/to/content.xml");
  # Alternatively, pass the XML string directly
  use Spreadsheet::ReadSXC qw(read_xml_string);
  use Archive::Zip;
  my $zip = Archive::Zip-&gt;new("/path/to/file.sxc");
  my $content = $zip-&gt;contents('content.xml');
  my $workbook_ref = read_xml_string($content);
  # Control the output through a hash of options (below are the defaults):
  my %options = (
    ReplaceNewlineWith  =&gt; "",
    IncludeCoveredCells =&gt; 0,
    DropHiddenRows      =&gt; 0,
    DropHiddenColumns   =&gt; 0,
    NoTruncate          =&gt; 0,
    StandardCurrency    =&gt; 0,
    StandardDate        =&gt; 0,
    StandardTime        =&gt; 0,
    OrderBySheet        =&gt; 0,
    StrictErrors        =&gt; 0,
  );
  my $workbook_ref = read_sxc("/path/to/file.sxc", \%options );
  # Iterate over every worksheet, row, and cell:
  use Encode 'decode';
  foreach ( sort keys %$workbook_ref ) {
     print "Worksheet ", $_, " contains ", $#{$$workbook_ref{$_}} + 1, " row(s):\n";
     foreach ( @{$$workbook_ref{$_}} ) {
        foreach ( map { defined $_ ? $_ : '' } @{$_} ) {
          my $str = decode('UTF-8', $_);
          print " '$str'";
        }
        print "\n";
     }
  }
  # Cell D2 of worksheet "Sheet1"
  $cell = $$workbook_ref{"Sheet1"}[1][3];
  # Row 1 of worksheet "Sheet1":
  @row = @{$$workbook_ref{"Sheet1"}[0]};
  # Worksheet "Sheet1":
  @sheet = @{$$workbook_ref{"Sheet1"}};</code></pre><h2>DESCRIPTION</h2>
<p>Spreadsheet::ReadSXC extracts data from OpenOffice 1.x spreadsheet files (.sxc). It exports the function <b>read_sxc()</b> which takes a filename and an optional reference to a hash of options as arguments and returns a reference to a hash of references to two-dimensional arrays. The hash keys correspond to the names of worksheets in the OpenOffice workbook. The two-dimensional arrays correspond to rows and cells in the respective spreadsheets. If you don't like this because the order of sheets is not preserved in a hash, read on. The 'OrderBySheet' option provides an array of hashes instead.</p>
<p>If you prefer to unpack the .sxc file yourself, you can use the function <b>read_xml_file()</b> instead and pass the path to content.xml as an argument. Or you can extract the XML string from content.xml and pass the string to the function <b>read_xml_string()</b>. Both functions also take a reference to a hash of options as an optional second argument.</p>
<p>Spreadsheet::ReadSXC uses XML::Twig to parse the XML contained in .sxc files. Only the contents of text:p elements are returned, not the actual values of table:value attributes. For example, a cell might have a table:value-type attribute of &quot;currency&quot;, a table:value attribute of &quot;-1500.99&quot; and a table:currency attribute of &quot;USD&quot;. The text:p element would contain &quot;-$1,500.99&quot;. This is the string which is returned by the <b>read_sxc()</b> function, not the value of -1500.99.</p>
<p>Spreadsheet::ReadSXC was written with data import into an SQL database in mind. Therefore empty spreadsheet cells correspond to undef values in array rows. The example code above shows how to replace undef values with empty strings.</p>
<p>If the .sxc file contains an empty spreadsheet its hash element will point to an empty array (unless you use the 'NoTruncate' option in which case it will point to an array of an array containing one undefined element).</p>
<p>OpenOffice uses UTF-8 encoding. It depends on your environment how the data returned by the XML Parser is best handled:</p>

<pre>  use Unicode::String qw(latin1 utf8);
  $unicode_string = utf8($$workbook_ref{&quot;Sheet1&quot;}[0][0])-&gt;as_string;
  # this will not work for characters outside ISO-8859-1:
  $latin1_string = utf8($$workbook_ref{&quot;Sheet1&quot;}[0][0])-&gt;latin1;
</pre>
<p>Of course there are other modules than Unicode::String on CPAN that handle conversion between encodings. It's your choice.</p>
<p>Table rows in .sxc files may have a &quot;table:number-rows-repeated&quot; attribute, which is often used for consecutive empty rows. When you format whole rows and/or columns in OpenOffice, it sets the numbers of rows in a worksheet to 32,000 and the number of columns to 256, even if only a few lower-numbered rows and cells actually contain data. Spreadsheet::ReadSXC truncates such sheets so that there are no empty rows after the last row containing data and no empty columns after the last column containing data (unless you use the 'NoTruncate' option).</p>
<p>Still it is perfectly legal for an .sxc file to apply the &quot;table:number-rows-repeated&quot; attribute to rows that actually contain data (although I have only been able to produce such files manually, not through OpenOffice itself). To save on memory usage in these cases, Spreadsheet::ReadSXC does not copy rows by value, but by reference (remember that multi-dimensional arrays in Perl are really arrays of references to arrays). Therefore, if you change a value in one row, it is possible that you find the corresponding value in the next row changed, too:</p>

<pre>  $$workbook_ref{&quot;Sheet1&quot;}[0][0] = 'new string';
  print $$workbook_ref{&quot;Sheet1&quot;}[1][0];
</pre>
<p>As of version 0.20 the references returned by <b>read_sxc()</b> et al. remain valid after subsequent calls to the same function. In earlier versions, calling <b>read_sxc()</b> with a different file as the argument would change the data referenced by the original return value, so you had to derefence it before making another call. Thanks to H. Merijn Brand for fixing this.</p> <h2>OPTIONS</h2>
<dl> 
<dt>StrictErrors</dt> 
<dd>Turn on error reporting by using &quot;croak&quot;. Otherwise, functions silently return &quot;undef&quot; when errors are encountered.</dd> 
<dt>ReplaceNewlineWith</dt> 
<dd>By default, newlines within cells are ignored and all lines in a cell are concatenated to a single string which does not contain a newline. To keep the newline characters, use the following key/value pair in your hash of options:  <pre>  ReplaceNewlineWith =&gt; &quot;\n&quot;
    </pre> <p>However, you may replace newlines with any string you like.</p> </dd> 
<dt>IncludeCoveredCells</dt> 
<dd>By default, the content of cells that are covered by other cells is ignored because you wouldn't see it in OpenOffice unless you unmerge the merged cells. To include covered cells in the data structure which is returned by <b>parse_sxc()</b>, use the following key/value pair in your hash of options:  <pre>  IncludeCoveredCells =&gt; 1
    </pre> </dd> 
<dt>DropHiddenRows</dt> 
<dd>By default, hidden rows are included in the data structure returned by <b>parse_sxc()</b>. To drop those rows, use the following key/value pair in your hash of options:  <pre>  DropHiddenRows =&gt; 1
    </pre> </dd> 
<dt>DropHiddenColumns</dt> 
<dd>By default, hidden columns are included in the data structure returned by <b>parse_sxc()</b>. To drop those rows, use the following key/value pair in your hash of options:  <pre>  DropHiddenColumns =&gt; 1
    </pre> </dd> 
<dt>NoTruncate</dt> 
<dd>By default, the two-dimensional arrays that contain the data within each worksheet are truncated to get rid of empty rows below the last row containing data and empty columns beyond the last column containing data. If you prefer to keep those rows and columns, use the following key/value pair in your hash of options:  <pre>  NoTruncate =&gt; 1
    </pre> </dd> 
<dt>StandardCurrency</dt> 
<dd>By default, cells are returned as formatted. If you prefer to obtain the value as contained in the table:value attribute, use the following key/value pair in your hash of options:  <pre>  StandardCurrency =&gt; 1
    </pre> </dd> 
<dt>StandardDate</dt> 
<dd>By default, date cells are returned as formatted. If you prefer to obtain the date value as contained in the table:date-value attribute, use the following key/value pair in your hash of options:  <pre>  StandardDate =&gt; 1
    </pre> </dd> 
<dt>StandardTime</dt> 
<dd>By default, time cells are returned as formatted. If you prefer to obtain the time value as contained in the table:time-value attribute, use the following key/value pair in your hash of options:  <pre>  StandardTime =&gt; 1
    </pre> <p>These options are a first step on the way to a different approach at reading data from .sxc files. There should be more options to read in values instead of the strings OpenOffice displays. It should give more flexibility in working with the data obtained from OpenOffice spreadsheets. 'float' and 'percentage' values could be next. 'currency' is less obvious, though, as we need to consider both its value and the 'table:currency' attribute. Formulas and array formulas are yet another issue. I probably won't deal with this until I've given this module an object-oriented interface.</p> </dd> 
<dt>OrderBySheet</dt> 
<dd>The disadvantage of storing worksheets by name in a hash is that the order of sheets is lost. If you prefer not to obtain such a hash, but an array of worksheets insted, use the following key/value pair in your hash of options:  <pre>  OrderBySheet =&gt; 1
    </pre> <p>Thus the read_sxc function will return an array of hashes, each of which will have two keys, &quot;label&quot; and &quot;data&quot;. The value of &quot;label&quot; is the name of the sheet. The value of data is a reference to a two-dimensional array containing rows and columns of the worksheet:</p>  <pre>  my $worksheets_ref = read_sxc(&quot;/path/to/file.sxc&quot;);
  my $name_of_first_sheet = $$worksheets_ref[0]{label};
  my $first_cell_of_first_sheet = $$worksheets_ref[0]{data}[0][0];
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2> <h3>read_sxc</h3>
<pre>  my $workbook_ref = read_sxc(&quot;/path/to/file.sxc&quot;);
</pre>
<p>Reads an SXC or ODS file given a filename and returns the worksheets as a data structure.</p> <h3>read_sxc_fh</h3>
<pre>    open my $fh = 'example.ods';
    my $sheet = read_sxc_fh( $fh );
</pre>
<p>Reads an SXC or ODS file given a filehandle and returns the worksheets as a data structure.</p> <h3>read_xml_file</h3>
<pre>  my $workbook_ref = read_xml_file(&quot;/path/to/content.xml&quot;);
</pre>
<p>Reads an XML file from a SXC or ODS file returns the worksheets as a data structure.</p> <h3>read_xml_string</h3>
<p>Parses an XML string and eturns the worksheets as a data structure.</p> <h2>Reading an SXC file from an URL</h2>
<pre>    use HTTP::Tiny;
    use Spreadsheet::Read;
    # Fetch data and return a filehandle to that data
    sub fetch_url {
        my( $url ) = @_;
        my $ua = HTTP::Tiny-&gt;new;
        my $res = $ua-&gt;get( $url );
        open my $fh, '&lt;', \$res-&gt;{content};
        return $fh
    }
    my $fh = fetch_url('http://example.com/example.ods');
    my $sheet = read_sxc_fh( $fh );
</pre> <h2>BUG TRACKER</h2>
<p>Please report bugs in this module via the Github bug queue at &lt;https://github.com/Corion/Spreadsheet-ReadSXC/issues&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;https://www.openoffice.org/xml/general.html&gt; has extensive documentation of the OpenOffice 1.x XML file format (soon to be replaced by the OASIS file format (ODS), see &lt;http://docs.oasis-open.org/office/v1.2/OpenDocument-v1.2.pdf&gt;).</p> <h2>AUTHOR</h2>
<p>Christoph Terhechte, &lt;terhechte@cpan.org&gt;</p> <h2>MAINTAINER</h2>
<p>Max Maischein, &lt;mailto:corion@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005-2019 by Christoph Terhechte</p>
<p>Copyright 2019-2024 by Max Maischein</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
