---
title: "Text::MarkdownTable(3)"
name: "text-markdowntable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-markdowntable/"
description: "Text::MarkdownTable – Write Markdown syntax tables from data"
---

<p>Text::MarkdownTable – Write Markdown syntax tables from data</p> <h2>SYNOPSIS</h2>
<pre><code>  my $table = Text::MarkdownTable-&gt;new;
  $table-&gt;add({one=&gt;"a",two=&gt;"table"});
  $table-&gt;add({one=&gt;"is",two=&gt;"nice"});
  $table-&gt;done;
  | one | two   |
  |-----|-------|
  | a   | table |
  | is  | nice  |
  Text::MarkdownTable-&gt;new( columns =&gt; ['X','Y','Z'], edges =&gt; 0 )
    -&gt;add({a=&gt;1,b=&gt;2,c=&gt;3})-&gt;done;
  X | Y | Z
  --|---|--
  1 | 2 | 3</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to write data in tabular form, formatted in MultiMarkdown syntax. The resulting format can be used for instance to display CSV data or to include data tables in Markdown files. Newlines and vertical bars in table cells are replaced by a space character and cell values can be truncated.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
<dd>Filename, GLOB, scalar reference or IO::Handle to write to (default STDOUT).</dd> 
<dt>fields</dt> 
<dd>Array, hash reference, or comma-separated list of fields/columns.</dd> 
<dt>columns</dt> 
<dd>Column names. By default field names are used.</dd> 
<dt>widths</dt> 
<dd>Column widths. By default column widths are calculated automatically to the width of the widest value. With given widths, the table is directly be written without buffering and large table cell values are truncated.</dd> 
<dt>header</dt> 
<dd>Include header lines. Enabled by default.</dd> 
<dt>edges</dt> 
<dd>Include border before first column and after last column. Enabled by default. Note that single-column tables don't not look like tables if edges are disabled.</dd> 
<dt>condense</dt> 
<dd>Write table unbuffered in condense format:  <pre>  one|two
  ---|---
  a|table
  is|nice
    </pre> <p>Note that single-column tables are don't look like tables on condense format.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>add( $row )</dt> 
<dd>Add a row as hash reference. Returns the table instance.</dd> 
<dt>streaming</dt> 
<dd>Returns whether rows are directly written or buffered until &quot;done&quot; is called.</dd> 
<dt>done</dt> 
<dd>Finish and write the table unless it has already been written in &quot;streaming&quot; mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Catmandu::Exporter::Table for an application of this module that can be used to easily convert data to Markdown tables.</p>
<p>Similar table-generating modules include:</p>
<dl> 
<dt>Text::Table::Tiny</dt> 
 
<dt>Text::TabularDisplay</dt> 
 
<dt>Text::SimpleTable</dt> 
 
<dt>Text::Table</dt> 
 
<dt>Text::ANSITable</dt> 
 
<dt>Text::ASCIITable</dt> 
 
<dt>Text::UnicodeBox::Table</dt> 
 
<dt>Table::Simple</dt> 
 
<dt>Text::SimpleTable</dt> 
 
<dt>Text::SimpleTable::AutoWidth</dt> 

</dl> <h2>AUTHOR</h2>
<p>Jakob Voss &lt;jakob.voss@gbv.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014- Jakob Voss</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
