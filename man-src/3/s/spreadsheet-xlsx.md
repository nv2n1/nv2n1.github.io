---
title: "Spreadsheet::XLSX(3)"
name: "spreadsheet-xlsx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-xlsx/"
description: "Spreadsheet::XLSX – Perl extension for reading MS Excel 2007 files."
---

<p>Spreadsheet::XLSX – Perl extension for reading MS Excel 2007 files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Iconv;
    my $converter = Text::Iconv-&gt;new("utf-8", "windows-1251");
    
    # Text::Iconv is not really required.
    # This can be any object with the convert method. Or nothing.
    
    use Spreadsheet::XLSX;
    
    my $excel = Spreadsheet::XLSX-&gt;new('test.xlsx', $converter);
    
    foreach my $sheet (@{$excel-&gt;{Worksheet}}) {
    
        printf("Sheet: %s\n", $sheet-&gt;{Name});
        
        $sheet-&gt;{MaxRow} ||= $sheet-&gt;{MinRow};
        
        foreach my $row ($sheet-&gt;{MinRow} .. $sheet-&gt;{MaxRow}) {
             
            $sheet-&gt;{MaxCol} ||= $sheet-&gt;{MinCol};
            
            foreach my $col ($sheet-&gt;{MinCol} ..  $sheet-&gt;{MaxCol}) {
            
                my $cell = $sheet-&gt;{Cells}[$row][$col];
        
                if ($cell) {
                    printf("( %s , %s ) =&gt; %s\n", $row, $col, $cell-&gt;{Val});
                }
        
            }
        
        }
    
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a (quick and dirty) emulation of Spreadsheet::ParseExcel for Excel 2007 (.xlsx) file format. It supports styles and many of Excel's quirks, but not all. It populates the classes from Spreadsheet::ParseExcel for interoperability; including Workbook, Worksheet, and Cell.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Spreadsheet::ParseXLSX</dt> 
<dd>This module (Spradsheet::XLSX) has some serious issues with the way it uses regexs for parsing the XML. I would strongly encourage switching to Spreadsheet::ParseXLSX which takes a more reliable approach.</dd> 
<dt>Text::CSV_XS, Text::CSV_PP</dt> 
 
<dt>Spreadsheet::ParseExcel</dt> 
 
<dt>Spreadsheet::ReadSXC</dt> 
 
<dt>Spreadsheet::BasicRead</dt> 
<dd>for xlscat likewise functionality (Excel only)</dd> 
<dt>Spreadsheet::ConvertAA</dt> 
<dd>for an alternative set of cell2cr() / cr2cell() pair</dd> 
<dt>Spreadsheet::Perl</dt> 
<dd>offers a Pure Perl implementation of a spreadsheet engine. Users that want this format to be supported in Spreadsheet::Read are hereby motivated to offer patches. It's not high on my todo-list.</dd> 
<dt>xls2csv</dt> 
<dd>&lt;https://metacpan.org/release/KEN/xls2csv-1.07&gt; offers an alternative for my &quot;xlscat -c&quot;, in the xls2csv tool, but this tool focusses on character encoding transparency, and requires some other modules.</dd> 
<dt>Spreadsheet::Read</dt> 
<dd>read the data from a spreadsheet (interface module)</dd>
</dl> <h2>AUTHOR</h2>
<p>Dmitry Ovsyanko, &lt;do@eludia.ru&gt;, http://eludia.ru/wiki/</p>
<p>Patches by:</p>

<pre>        Steve Simms
        Joerg Meltzer
        Loreyna Yeung   
        Rob Polocz
        Gregor Herrmann
        H.Merijn Brand
        endacoe
        Pat Mariani
        Sergey Pushkin
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<pre>        Thanks to TrackVia Inc. (http://www.trackvia.com) for paying for Rob Polocz working time.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008 by Dmitry Ovsyanko</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
