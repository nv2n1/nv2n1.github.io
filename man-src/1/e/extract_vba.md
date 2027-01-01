---

title: "extract_vba(1)"
name: "extract_vba"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extract_vba/"
description: "extract_vba – A utility to extract a VBA project from an Excel 2007+ xlsm file."
---

<p>extract_vba – A utility to extract a VBA project from an Excel 2007+ xlsm file.</p> <h2>DESCRIPTION</h2>
<p>This utility is used to extract the VBA project binary from an Excel 2007+ xlsm file. The VBA project can then be added to an Excel::Writer::XLSX file to enable it to have macros.</p>
<p>An &quot;xlsm&quot; file is a version of an Excel &quot;xlsx&quot; file that contains an additional VBA project binary file. The &quot;xlsm&quot; file format is a collection of mainly XML files in a ZIP container.</p>
<p>The extracted VBA project is an OLE Compound Document in binary format. It is named &quot;vbaProject.bin&quot; and is generally located in the &quot;xl&quot; directory of the &quot;xlsm&quot; file.</p>
<p>See the add_vba_project() section of the Excel::Writer::XLSX documentation for more details.</p>
<p>Note: you can also extract the VBA project from an &quot;xlsm&quot; file using the standard Linux &quot;unzip&quot; command:</p>

<pre>    unzip -j macro01.xlsm xl/vbaProject.bin
</pre>
<p>On Windows you can use any suitable Unzip application.</p> <h2>SYNOPSIS</h2>
<pre><code>    $ extract_vba file.xlsm
    Extracted 'vbaProject.bin' successfully
    $ extract_vba -h # For help.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help or -h</b></dt> 
<dd>Print the help documentation.</dd>
</dl> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>VERSION</h2>
<p>Version 0.01.</p> <h2>COPYRIGHT</h2>
<p>(c) MMXV, John McNamara.</p>
<p>All Rights Reserved. This program is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
