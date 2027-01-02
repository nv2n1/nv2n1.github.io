---
title: "ktImportText(1)"
name: "ktimporttext"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimporttext/"
description: "ktImportText – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportText – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>Creates a Krona chart from text files listing quantities and lineages.</dd> 
 
<dd>ktImportText \</dd> 
 
<dd>[options] \ text_1[,name_1] \ [text_2[,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>text</dt> 
<dd>Tab-delimited text file. Each line should be a number followed by a list of wedges to contribute to (starting from the highest level). If no wedges are listed (and just a quantity is given), it will contribute to the top level. If the same lineage is listed more than once, the values will be added. Quantities can be omitted if <b>-q</b> is specified. Lines beginning with &quot;#&quot; will be ignored. By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'text.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'all']</dd> 
<dt>[-q]</dt> 
<dd>Files do not have a field for quantity.</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd>
</dl>
