---
title: "SQL::Translator::Producer::HTML(3)"
name: "sql-translator-producer-html"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-html/"
description: "SQL::Translator::Producer::HTML – HTML producer for SQL::Translator"
---

<p>SQL::Translator::Producer::HTML – HTML producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator::Producer::HTML;</code></pre><h2>DESCRIPTION</h2>
<p>Creates an HTML document describing the tables.</p>
<p>The HTML produced is composed of a number of tables:</p>
<dl> 
<dt>Links</dt> 
<dd>A link table sits at the top of the output, and contains anchored links to elements in the rest of the document. <p>If the <i>nolinktable</i> producer arg is present, then this table is not produced.</p> </dd> 
<dt>Tables</dt> 
<dd>Each table in the schema has its own HTML table. The top row is a row of &lt;th&gt; elements, with a class of <b>FieldHeader</b>; these elements are <i>Field Name</i>, <i>Data Type</i>, <i>Size</i>, <i>Default Value</i>, <i>Other</i> and <i>Foreign Key</i>. Each successive row describes one field in the table, and has a class of <b>FieldCell$item</b>, where $item id corresponds to the label of the column. For example:  <pre>    &lt;tr&gt;
        &lt;td class=&quot;FieldCellName&quot;&gt;&lt;a name=&quot;random-id&quot;&gt;id&lt;/a&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellType&quot;&gt;int&lt;/td&gt;
        &lt;td class=&quot;FieldCellSize&quot;&gt;11&lt;/td&gt;
        &lt;td class=&quot;FieldCellDefault&quot;&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellOther&quot;&gt;PRIMARY KEY, NOT NULL&lt;/td&gt;
        &lt;td class=&quot;FieldCellFK&quot;&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
        &lt;td class=&quot;FieldCellName&quot;&gt;&lt;a name=&quot;random-foo&quot;&gt;foo&lt;/a&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellType&quot;&gt;varchar&lt;/td&gt;
        &lt;td class=&quot;FieldCellSize&quot;&gt;255&lt;/td&gt;
        &lt;td class=&quot;FieldCellDefault&quot;&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellOther&quot;&gt;NOT NULL&lt;/td&gt;
        &lt;td class=&quot;FieldCellFK&quot;&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
        &lt;td class=&quot;FieldCellName&quot;&gt;&lt;a name=&quot;random-updated&quot;&gt;updated&lt;/a&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellType&quot;&gt;timestamp&lt;/td&gt;
        &lt;td class=&quot;FieldCellSize&quot;&gt;0&lt;/td&gt;
        &lt;td class=&quot;FieldCellDefault&quot;&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellOther&quot;&gt;&lt;/td&gt;
        &lt;td class=&quot;FieldCellFK&quot;&gt;&lt;/td&gt;
    &lt;/tr&gt;
    </pre> </dd>
</dl>
<p>Unless the <i>nowrap</i> producer arg is present, the HTML will be enclosed in a basic HTML header and footer.</p>
<p>If the <i>pretty</i> producer arg is present, the generated HTML will be nicely spaced and human-readable. Otherwise, it will have very little insignificant whitespace and be generally smaller.</p> <h2>AUTHORS</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;, Darren Chamberlain &lt;darren@cpan.org&gt;.</p>
