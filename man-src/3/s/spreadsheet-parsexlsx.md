---
title: "Spreadsheet::ParseXLSX(3)"
name: "spreadsheet-parsexlsx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-parsexlsx/"
description: "Spreadsheet::ParseXLSX – parse XLSX files"
---

<p>Spreadsheet::ParseXLSX – parse XLSX files</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  use Spreadsheet::ParseXLSX;
  my $parser = Spreadsheet::ParseXLSX-&gt;new;
  my $workbook = $parser-&gt;parse("file.xlsx");
  # see Spreadsheet::ParseExcel for further documentation</code></pre><h2>DESCRIPTION</h2>
<p>This module is an adaptor for Spreadsheet::ParseExcel that reads XLSX files. For documentation about the various data that you can retrieve from these classes, please see Spreadsheet::ParseExcel, Spreadsheet::ParseExcel::Workbook, Spreadsheet::ParseExcel::Worksheet, and Spreadsheet::ParseExcel::Cell.</p> <h2>METHODS</h2> <h3>new(%opts)</h3>
<p>Returns a new parser instance. Takes a hash of parameters:</p>
<dl> 
<dt>Password</dt> 
<dd>Password to use for decrypting encrypted files.</dd>
</dl> <h3>parse($file, $formatter)</h3>
<p>Parses an XLSX file. Parsing errors throw an exception. $file can be either a filename or an open filehandle. Returns a Spreadsheet::ParseExcel::Workbook instance containing the parsed data. The $formatter argument is an optional formatter class as described in Spreadsheet::ParseExcel.</p> <h2>INCOMPATIBILITIES</h2>
<p>This module returns data using classes from Spreadsheet::ParseExcel, so for the most part, it should just be a drop-in replacement. That said, there are a couple areas where the data returned is intentionally different:</p>
<dl> 
<dt>Colors</dt> 
<dd>In Spreadsheet::ParseExcel, colors are represented by integers which index into the color table, and you have to use &quot;Spreadsheet::ParseExcel-&gt;ColorIdxToRGB&quot; in order to get the actual value out. In Spreadsheet::ParseXLSX, while the color table still exists, cells are also allowed to specify their color directly rather than going through the color table. In order to avoid confusion, I normalize all color values in Spreadsheet::ParseXLSX to their string RGB format (&quot;#0088ff&quot;). This affects the &quot;Fill&quot;, &quot;BdrColor&quot;, and &quot;BdrDiag&quot; properties of formats, and the &quot;Color&quot; property of fonts. Note that the default color is represented by &quot;undef&quot; (the same thing that &quot;ColorIdxToRGB&quot; would return).</dd> 
<dt>Formulas</dt> 
<dd>Spreadsheet::ParseExcel doesn't support formulas. Spreadsheet::ParseXLSX provides basic formula support by returning the text of the formula as part of the cell data. You can access it via &quot;$cell-&gt;{Formula}&quot;. Note that the restriction still holds that formula cell values aren't available unless they were explicitly provided when the spreadsheet was written.</dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt>Large spreadsheets may cause segfaults on perl 5.14 and earlier</dt> 
<dd>This module internally uses XML::Twig, which makes it potentially subject to Bug #71636 for XML-Twig: Segfault with medium-sized document &lt;https://rt.cpan.org/Public/Bug/Display.html?id=71636&gt; on perl versions 5.14 and below (the underlying bug with perl weak references was fixed in perl 5.15.5). The larger and more complex the spreadsheet, the more likely to be affected, but the actual size at which it segfaults is platform dependent. On a 64-bit perl with 7.6gb memory, it was seen on spreadsheets about 300mb and above. You can work around this adding XML::Twig::_set_weakrefs(0) to your code before parsing the spreadsheet, although this may have other consequences such as memory leaks.</dd> 
<dt>Worksheets without the &quot;dimension&quot; tag are not supported</dt> 
 
<dt>Intra-cell formatting is discarded</dt> 
 
<dt>Shared formulas are not supported</dt> 
<dd>Shared formula support will require an actual formula parser and quite a bit of custom logic, since the only thing stored in the document is the formula for the base cell - updating the cell references in the formulas in the rest of the cells is handled by the application. Values for these cells are still handled properly.</dd>
</dl>
<p>In addition, there are still a few areas which are not yet implemented (the XLSX spec is quite large). If you run into any of those, bug reports are quite welcome.</p>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/MichaelDaum/spreadsheet-parsexlsx/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Spreadsheet::ParseExcel: The equivalent, for XLS files.</p>
<p>Spreadsheet::XLSX: An older, less robust and featureful implementation.</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc Spreadsheet::ParseXLSX
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Spreadsheet-ParseXLSX&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Spreadsheet-ParseXLSX&gt;</p> </li> <li>Github <p>&lt;https://github.com/MichaelDaum/spreadsheet-parsexlsx&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Spreadsheet-ParseXLSX&gt;</p> </li>
</ul> <h2>SPONSORS</h2>
<p>Parts of this code were paid for by</p>
<dl> 
<dt>Socialflow &lt;http://socialflow.com&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex &lt;asb@cpan.org&gt;</li> <li>Alexey Mazurin &lt;mazurin.alexey@gmail.com&gt;</li> <li>Daryl Anderman &lt;daryl@273kelvin.ca&gt;</li> <li>Dave Clarke &lt;david_clarke@verizon.net&gt;</li> <li>Fitz Elliott &lt;felliott@fiskur.org&gt;</li> <li>FL &lt;f20@reckon.co.uk&gt;</li> <li>Gareth Tunley &lt;gjtunley@gmail.com&gt;</li> <li>Meredith Howard &lt;mhoward@roomag.org&gt;</li> <li>Michael Conrad &lt;mike@nrdvana.net&gt;</li> <li>Michael Daum &lt;daum@michaeldaumconsulting.com&gt;</li> <li>Nick Moore &lt;nick.moore@strategicdata.com.au&gt;</li> <li>oharakouhei &lt;gofue0723@gmail.com&gt;</li> <li>rdboisvert &lt;rdbprog@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Robert Boisvert &lt;robert.boisvert@PABET-J069H12.sncrcorp.net&gt;</li> <li>Steve Simms &lt;steve@deefs.net&gt;</li> <li>Stuart Watt &lt;stuart@morungos.com&gt;</li> <li>theevilapplepie &lt;theevilapplepie@gmail.com&gt;</li> <li>zhouzhen1 &lt;zhouzhen1@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2026 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
