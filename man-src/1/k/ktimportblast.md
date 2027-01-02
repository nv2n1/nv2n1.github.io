---
title: "ktImportBLAST(1)"
name: "ktimportblast"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktimportblast/"
description: "ktImportBLAST – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktImportBLAST – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Creates a Krona chart of taxonomic classifications computed from tabular BLAST results.</p>
<p>ktImportBLAST \</p>
<dl> 
 
<dd>[options] \ blast_output_1[:magnitudes_1][,name_1] \ [blast_output_2[:magnitudes_2][,name_2]] \ ...</dd>
</dl>
<dl> 
<dt>blast_output</dt> 
<dd>File containing BLAST results in tabular format (&quot;Hit table (text)&quot; when downloading from NCBI). If running BLAST locally, subject IDs in the local database must contain accession numbers, either bare or in the fourth field of the pipe-separated (&quot;gi|12345|xx|ABC123.1|&quot;) format. By default, separate datasets will be created for each input (see [-c]).</dd> 
<dt>magnitudes</dt> 
<dd>Optional file listing query IDs with magnitudes, separated by tabs. This can be used to account for read length or contig depth to obtain a more accurate representation of abundance. By default, query sequences without specified magnitudes will be assigned a magnitude of 1. Magnitude files for assemblies in ACE format can be created with ktGetContigMagnitudes.</dd> 
<dt>name</dt> 
<dd>A name to show in the list of datasets in the Krona chart (if multiple input files are present and [-c] is not specified). By default, the basename of the file will be used.</dd> 
<dt>[-o &lt;string&gt;]</dt> 
<dd>Output file name. [Default: 'blast.krona.html']</dd> 
<dt>[-n &lt;string&gt;]</dt> 
<dd>Name of the highest level. [Default: 'Root']</dd> 
<dt>[-t &lt;number&gt;]</dt> 
<dd>Threshold for bit score differences when determining &quot;best&quot; hits. Hits with scores that are within this distance of the highest score will be included when computing the lowest common ancestor (or picking randomly if <b>-r</b> is specified). [Default: '3']</dd> 
<dt>[-i]</dt> 
<dd>Include a wedge for queries with no hits.</dd> 
<dt>[-f]</dt> 
<dd>If any best hits have unknown accessions, force classification to root instead of ignoring them.</dd> 
<dt>[-r]</dt> 
<dd>Pick from the best hits randomly instead of finding the lowest common ancestor.</dd> 
<dt>[-p]</dt> 
<dd>Use percent identity for average scores instead of log[10] e-value.</dd> 
<dt>[-b]</dt> 
<dd>Use bit score for average scores instead of log[10] e-value.</dd> 
<dt>[-c]</dt> 
<dd>Combine data from each file, rather than creating separate datasets within the chart.</dd> 
<dt>[-d &lt;integer&gt;]</dt> 
<dd>Maximum depth of wedges to include in the chart.</dd> 
<dt>[-k]</dt> 
<dd>Show the &quot;cellular organisms&quot; taxon (collapsed by default).</dd> 
<dt>[-K]</dt> 
<dd>Collapse assignments to taxa with ranks labeled &quot;no rank&quot; by moving up to parent.</dd> 
<dt>[-x &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;bad&quot; scores. [Default: '0']</dd> 
<dt>[-y &lt;integer&gt;]</dt> 
<dd>Hue (0-360) for &quot;good&quot; scores. [Default: '120']</dd> 
<dt>[-u &lt;string&gt;]</dt> 
<dd>URL of Krona resources to use instead of bundling them with the chart (e.g. &quot;http://krona.sourceforge.net&quot;). Reduces size of charts and allows updates, though charts will not work without access to this URL.</dd> 
<dt>[-qp &lt;string&gt;]</dt> 
<dd>Url to send query IDs to (instead of listing them) for each wedge. The query IDs will be sent as a comma separated list in the POST variable &quot;queries&quot;, with the current dataset index (from 0) in the POST variable &quot;dataset&quot;. The url can include additional variables encoded via GET.</dd> 
<dt>[-tax &lt;string&gt;]</dt> 
<dd>Path to directory containing a taxonomy database to use. [Default: '/usr/share/perl5/KronaTools/taxonomy']</dd> 
<dt>[-e &lt;number&gt;]</dt> 
<dd>E-value factor for determining &quot;best&quot; hits. A bit score difference threshold (<b>-t</b>) is recommended instead to avoid comparing e-values that BLAST reports as 0 due to floating point underflow. However, an e-value factor should be used if the input is a concatination of BLASTs against different databases.</dd>
</dl>
