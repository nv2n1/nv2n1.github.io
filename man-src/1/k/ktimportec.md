---
title: "ktImportEC(1)"
name: "ktimportec"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportec/"
description: "ktImportEC – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportEC – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Creates a Krona chart of abundances of EC (Enzyme Commission) numbers in tab-delimited files.</p>
<dl> 
 
<dd>ktImportEC \</dd> 
 
<dd>[options] \ ec_numbers_1[:magnitudes_1][,name_1] \ [ec_numbers_2[:magnitudes_2][,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>ec_numbers</dt> 
<dd>Tab-delimited files with EC numbers and (optionally) query IDs, magnitudes and scores. By default, query IDs, EC numbers and scores will be taken from columns 1, 2 and 3, respectively (see <b>-q</b>, <b>-e</b>, <b>-s</b>, and <b>-m</b>). By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>magnitudes</dt> 
<dd>Optional file listing query IDs with magnitudes, separated by tabs. This can be used to account for read length or contig depth to obtain a more accurate representation of abundance. By default, query sequences without specified magnitudes will be assigned a magnitude of 1. Magnitude files for assemblies in ACE format can be created with ktGetContigMagnitudes.</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'ec.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'root']</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-q &lt;integer&gt;]</dt> 
<dd>Column of input files to use as query ID. Required if magnitude files are specified. [Default: '1']</dd> 
<dt>[-e &lt;integer&gt;]</dt> 
<dd>Column of input files to use as EC number. [Default: '2']</dd> 
<dt>[-s &lt;integer&gt;]</dt> 
<dd>Column of input files to use as score. [Default: '3']</dd> 
<dt>[-m &lt;integer&gt;]</dt> 
<dd>Column of input files to use as magnitude. If magnitude files are specified, their magnitudes will override those in this column.</dd> 
<dt>[-i]</dt> 
<dd>Include a wedge for queries with no hits.</dd> 
<dt>[-d &lt;integer&gt;]</dt> 
<dd>Maximum depth of wedges to include in the chart.</dd> 
<dt>[-x &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;bad&quot; scores. [Default: '0']</dd> 
<dt>[-y &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;good&quot; scores. [Default: '120']</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd> 
<dt>[-qp &lt;string&gt;]</dt> 
<dd>Url to send query IDs to (instead of listing them) for each wedge. The query IDs will be sent as a comma separated list in the POST variable &quot;queries&quot;, with the current dataset index (from 0) in the POST variable &quot;dataset&quot;. The url can include additional variables encoded via GET.</dd>
</dl>
