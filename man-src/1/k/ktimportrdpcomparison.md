---
title: "ktImportRDPComparison(1)"
name: "ktimportrdpcomparison"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportrdpcomparison/"
description: "ktImportRDPComparison – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportRDPComparison – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>Creates a Krona chart from an RDP library comparison.</dd> 
 
<dd>ktImportRDPComparison [options] rdp_comparison [name1] [name2]</dd>
</dl>
<dl> 
<dt>rdp_comparison</dt> 
<dd>RDP comparison result downloaded as text.</dd> 
<dt>name</dt> 
<dd>A name for each library to appear in the chart. The default is &quot;Library [1/2]&quot;.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'rdp.comp.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'root']</dd> 
<dt>[-d &lt;integer&gt;]</dt> 
<dd>Maximum depth of wedges to include in the chart.</dd> 
<dt>[-x &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;bad&quot; scores. [Default: '0']</dd> 
<dt>[-y &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;good&quot; scores. [Default: '120']</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd>
</dl>
