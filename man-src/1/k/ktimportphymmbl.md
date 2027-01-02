---
title: "ktImportPhymmBL(1)"
name: "ktimportphymmbl"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportphymmbl/"
description: "ktImportPhymmBL – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportPhymmBL – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Creates a Krona chart of Phymm or PhymmBL results. Note: Since confidence scores are not given for species/subspecies classifications, they inheret confidence scores from genus classifications.</p>
<p>ktImportPhymmBL \</p>
<dl> 
 
<dd>[options] \ phymmbl_results_1[:magnitudes_1][,name_1] \ [phymmbl_results_2[:magnitudes_2][,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>phymmbl_results</dt> 
<dd>PhymmBL results files (results.03.*). Results can also be from Phymm alone (results.01.*), but [-p] must be specified. By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>magnitudes</dt> 
<dd>Optional file listing query IDs with magnitudes, separated by tabs. This can be used to account for read length or contig depth to obtain a more accurate representation of abundance. By default, query sequences without specified magnitudes will be assigned a magnitude of 1. Magnitude files for assemblies in ACE format can be created with ktGetContigMagnitudes.</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'phymm(bl).krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'all']</dd> 
<dt>[-m &lt;number&gt;]</dt> 
<dd>Minimum confidence. Each query sequence will only be added to taxa that were predicted with a confidence score of at least this value.</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-d &lt;integer&gt;]</dt> 
<dd>Maximum depth of wedges to include in the chart.</dd> 
<dt>[-x &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;bad&quot; scores. [Default: '0']</dd> 
<dt>[-y &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;good&quot; scores. [Default: '120']</dd> 
<dt>[-p]</dt> 
<dd>Input is phymm only (no confidence scores).</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd> 
<dt>[-qp &lt;string&gt;]</dt> 
<dd>Url to send query IDs to (instead of listing them) for each wedge. The query IDs will be sent as a comma separated list in the POST variable &quot;queries&quot;, with the current dataset index (from 0) in the POST variable &quot;dataset&quot;. The url can include additional variables encoded via GET.</dd>
</dl>
