---
title: "ktImportRDP(1)"
name: "ktimportrdp"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportrdp/"
description: "ktImportRDP – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportRDP – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>Creates a Krona chart from RDP classifications.</dd>
</dl>
<p>ktImportRDP \</p>
<dl> 
 
<dd>[options] \ rdp_details_1[,name_1] \ [rdp_details_2[,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>rdp_details</dt> 
<dd>RDP assignment details downloaded as text from the RDP Classifier web portal or output by the command line RDP Classifier or Multiclassifier. By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'rdp.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'root']</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-m &lt;number&gt;]</dt> 
<dd>Minimum confidence. Each query sequence will only be added to taxa that were predicted with a confidence score of at least this value.</dd> 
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
