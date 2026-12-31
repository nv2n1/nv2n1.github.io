---

title: "chartex(1)"
name: "chartex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chartex/"
description: "chartex – A utility to extract charts from an Excel file for insertion into a Spreadsheet::WriteExcel file."
---

<p>chartex – A utility to extract charts from an Excel file for insertion into a Spreadsheet::WriteExcel file.</p> <h2>DESCRIPTION</h2>
<p>This program is used for extracting one or more charts from an Excel file in binary format. The charts can then be included in a &quot;Spreadsheet::WriteExcel&quot; file.</p>
<p>See the &quot;add_chart_ext()&quot; section of the Spreadsheet::WriteExcel documentation for more details.</p> <h2>SYNOPSIS</h2>
<p>chartex [--chartname --help --man] file.xls</p><pre><code>    Options:
        --chartname -c  The root name for the extracted charts,
                        defaults to "chart".</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--chartname or -c</b></dt> 
<dd>This sets the root name for the extracted charts, defaults to &quot;chart&quot;. For example:  <pre>    $ chartex file.xls
    Extracting &quot;Chart1&quot; to chart01.bin
    $ chartex -c mychart file.xls
    Extracting &quot;Chart1&quot; to mychart01.bin
    </pre> </dd> 
<dt><b>--help or -h</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man or -m</b></dt> 
<dd>Prints the manual page and exits.</dd>
</dl> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>VERSION</h2>
<p>Version 0.02.</p> <h2>COPYRIGHT</h2>
<p>© MMV, John McNamara.</p>
<p>All Rights Reserved. This program is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
