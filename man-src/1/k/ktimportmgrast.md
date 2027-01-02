---
title: "ktImportMGRAST(1)"
name: "ktimportmgrast"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportmgrast/"
description: "ktImportMGRAST – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportMGRAST – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Creates a Krona chart from MG-RAST organism or functional analyses.</p>
<p>ktImportMGRAST \</p>
<dl> 
 
<dd>[options] \ mgrast_table_1[,name_1] \ [mgrast_table_2[,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>mgrast_table</dt> 
<dd>A table exported from MG-RAST. It can be from organism or functional analysis, but all tables being imported should be consistent. By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'mg-rast.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'all']</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-d &lt;integer&gt;]</dt> 
<dd>Maximum depth of wedges to include in the chart.</dd> 
<dt>[-x &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;bad&quot; scores. [Default: '0']</dd> 
<dt>[-y &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;good&quot; scores. [Default: '120']</dd> 
<dt>[-p]</dt> 
<dd>Use percent identity for average scores instead of log[10] e-value.</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd>
</dl>
