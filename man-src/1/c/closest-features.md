---
title: "closest-features(1)"
name: "closest-features"
section: "1"
letter: "c"
url: "/docs/linux/man/1-closest-features/"
description: "closest-features – manual page for closest-features 2.4.42+dfsg"
---

<p>closest-features – manual page for closest-features 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>closest-features</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd>
</dl>
<dl> 
<dt>version:</dt> 
<dd>2.4.42 (typical)</dd> 
<dt>authors:</dt> 
<dd>Shane Neph &amp; Scott Kuehn</dd>
</dl>
<p>USAGE: closest-features [Process-Flags] &lt;input-file&gt; &lt;query-file&gt;</p>
<dl> 
 
<dd>All input files must be sorted per sort-bed. The program accepts BED and Starch file formats May use '-' for a file to indicate reading from standard input (BED format only).</dd> 
 
<dd>For every element in &lt;input-file&gt;, determine the two elements from &lt;query-file&gt; falling</dd>
</dl>
<dl> 
<dt>nearest to its left and right edges (See NOTES below).</dt> 
<dd>By default, echo the &lt;input-file&gt;</dd>
<dd>element, followed by those left and right elements found in &lt;query-file&gt;.</dd> 
 
<dd>Process Flags:</dd></dl>
<dl> 
<dt><b>--chrom</b> &lt;chromosome&gt;</dt> 
<dd>Jump to and process data for given &lt;chromosome&gt; only.</dd> 
<dt><b>--closest</b></dt> 
<dd>Choose the closest element for output only. Ties go the left element.</dd> 
<dt><b>--delim</b> &lt;delim&gt;</dt> 
<dd>Change output delimiter from '|' to &lt;delim&gt; between columns (e.g. '\t')</dd> 
<dt><b>--dist</b></dt> 
<dd>Print the signed distances to the &lt;input-file&gt; element as additional columns of output. An overlapping element has a distance of 0.</dd> 
<dt><b>--ec</b></dt> 
<dd>Error check all input files (slower).</dd> 
<dt><b>--header</b></dt> 
<dd>Accept headers (VCF, GFF, SAM, BED, WIG) in any input file.</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message and exit successfully.</dd> 
<dt><b>--no-overlaps</b></dt> 
<dd>Overlapping elements from &lt;query-file&gt; will not be reported.</dd> 
<dt><b>--no-ref</b></dt> 
<dd>Do not echo elements from &lt;input-file&gt;.</dd> 
<dt><b>--no-query</b></dt> 
<dd>Do not echo elements from &lt;query-file&gt;.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program information.</dd>
<dd>NOTES:</dd> 
 
<dd>If an element from &lt;query-file&gt; overlaps the &lt;input-file&gt; element, its distance is zero.</dd></dl>
<dl> 
<dt>An overlapping element takes precedence over all non-overlapping elements.</dt> 
<dd>This is true</dd>
<dd>even when the overlapping element's edge-to-edge distance to the &lt;input-file&gt;'s element is greater than the edge-to-edge distance from a non-overlapping element.</dd> 
 
<dd>Overlapping elements may be ignored completely (no precedence) with <b>--no-overlaps</b>. Elements reported as closest to the left and right edges are never the same. When no qualifying element from &lt;query-file&gt; exists as a closest feature, 'NA' is reported.</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>closest-features</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>closest-features</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info closest-features</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
