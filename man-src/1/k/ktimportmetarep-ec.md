---
title: "ktImportMETAREP-EC(1)"
name: "ktimportmetarep-ec"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportmetarep-ec/"
description: "ktImportMETAREP-EC – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportMETAREP-EC – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>Creates a Krona chart of abundances of EC (Enzyme Commission) numbers in METAREP data folders. By default, queries with no EC number will be ignored (see <b>-i</b>).</dd>
</dl>
<p>ktImportMETAREP-EC \</p>
<dl> 
 
<dd>[options] \ metarep_folder_1[,name_1] \ [metarep_folder_2[,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>metarep_folder</dt> 
<dd>Unpacked METAREP data folder. By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'metarep-ec.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'root']</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-i]</dt> 
<dd>Include a wedge for queries with no hits.</dd> 
<dt>[-d &lt;integer&gt;]</dt> 
<dd>Maximum depth of wedges to include in the chart.</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd> 
<dt>[-qp &lt;string&gt;]</dt> 
<dd>Url to send query IDs to (instead of listing them) for each wedge. The query IDs will be sent as a comma separated list in the POST variable &quot;queries&quot;, with the current dataset index (from 0) in the POST variable &quot;dataset&quot;. The url can include additional variables encoded via GET.</dd> 
<dt>[-v]</dt> 
<dd>Verbose.</dd>
</dl>
