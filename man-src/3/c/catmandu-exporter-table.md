---
title: "Catmandu::Exporter::Table(3)"
name: "catmandu-exporter-table"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-table/"
description: "Catmandu::Exporter::Table – ASCII/Markdown table exporter"
---

<p>Catmandu::Exporter::Table – ASCII/Markdown table exporter</p> <h2>SYNOPSIS</h2>
<p>With catmandu command line client:</p><pre><code>  echo '{"one":"my","two":"table"} {"one":"is","two":"nice"}' | \ 
  catmandu convert JSON --multiline 1 to Table
  | one | two   |
  |-----|-------|
  | my  | table |
  | is  | nice  |
  catmandu convert CSV to Table --fields id,name --columns ID,Name &lt; sample.csv
  | ID | Name |
  |----|------|
  | 23 | foo  |
  | 42 | bar  |
  | 99 | doz  |</code></pre><p>In Perl scripts:</p><pre><code>  use Catmandu::Exporter::Table;
  my $exp = Catmandu::Exporter::Table-&gt;new;
  $exp-&gt;add({ title =&gt; "The Hobbit", author =&gt; "Tolkien" });
  $exp-&gt;add({ title =&gt; "Where the Wild Things Are", author =&gt; "Sendak" });
  $exp-&gt;add({ title =&gt; "One Thousand and One Nights" });
  $exp-&gt;commit;
  | author  | title                       |
  |---------|-----------------------------|
  | Tolkien | The Hobbit                  |
  | Sendak  | Where the Wild Things Are   |
  |         | One Thousand and One Nights |</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Exporter exports data in tabular form, formatted in MultiMarkdown syntax.</p>
<p>The output can be used for simple display, for instance to preview Excel files on the command line. Use Pandoc &lt;http://johnmacfarlane.net/pandoc/&gt; too further convert to other table formats, e.g. &quot;latex&quot;, &quot;html5&quot;, &quot;mediawiki&quot;:</p>

<pre>    catmandu convert XLS to Table &lt; sheet.xls | pandoc -t html5
</pre>
<p>By default columns are sorted alphabetically by field name.</p> <h2>CONFIGURATION</h2>
<p>Table output can be controlled with the options &quot;fields&quot;, &quot;columns&quot;, &quot;widths&quot;, and &quot;condense&quot; as documented in Text::MarkdownTable.</p>
<dl> 
<dt>file</dt> 
 
<dt>fh</dt> 
 
<dt>encoding</dt> 
 
<dt>fix</dt> 
<dd>Standard options of &lt;Catmandu:Exporter&gt;</dd> 
<dt>condense</dt> 
<dd>Write table in condense format with unaligned columns.</dd> 
<dt>fields</dt> 
<dd>Field names as comma-separated list or array reference.</dd> 
<dt>columns</dt> 
<dd>Column names as comma-separated list or array reference. By default field names are used as column names.</dd> 
<dt>header</dt> 
<dd>Include header lines. Enabled by default.</dd> 
<dt>widths</dt> 
<dd>Column widths as comma-separated list or array references. Calculated from all rows by default. Long cell values can get truncated with this option.</dd> 
<dt>schema</dt> 
<dd>Supply fields and (optionally) columns in a JSON Table Schema &lt;http://dataprotocols.org/json-table-schema/&gt; as JSON file or hash reference having the following structure:  <pre>  {
    &quot;fields: [
      { &quot;name&quot;: &quot;field-name-1&quot;, &quot;title&quot;: &quot;column title 1 (optional)&quot; },
      { &quot;name&quot;: &quot;field-name-2&quot;, &quot;title&quot;: &quot;column title 2 (optional)&quot; },
      ...
    ]
  }
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>See Catmandu::Exporter</p> <h2>SEE ALSO</h2>
<p>This module is based on Text::MarkdownTable.</p>
<p>Similar Catmandu Exporters for tabular data include Catmandu::Exporter::CSV, Catmandu::Exporter::XLS, and Catmandu::Exporter::XLSX.</p>
