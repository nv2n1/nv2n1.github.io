---
title: "bedmap(1)"
name: "bedmap"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bedmap/"
description: "bedmap – manual page for bedmap 2.4.42+dfsg"
---

<p>bedmap – manual page for bedmap 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>bedmap</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd>
</dl>
<dl> 
<dt>version:</dt> 
<dd>2.4.42 (typical)</dd> 
<dt>authors:</dt> 
<dd>Shane Neph &amp; Scott Kuehn</dd>
<dd>USAGE: bedmap [process-flags] [overlap-option] &lt;operation(s)...&gt; &lt;ref-file&gt; [map-file]</dd> 
 
<dd>Any input file must be sorted per the sort-bed utility. The program accepts BED and Starch file formats. You may use '-' for a BED file to indicate the input comes from stdin.</dd> 
 
<dd>Traverse &lt;ref-file&gt;, while applying &lt;operation(s)&gt; on qualified, overlapping elements from</dd></dl>
<dl> 
<dt>&lt;map-file&gt;.</dt> 
<dd>Output is one line for each line in &lt;ref-file&gt;, sent to standard output. There</dd>
<dd>is no limit on the number of operations you can specify to compute in one bedmap call.</dd> 
 
<dd>If &lt;map-file&gt; is omitted, the given file is treated as both the &lt;ref-file&gt; and &lt;map-file&gt;.</dd> 
 
<dd>This usage is more efficient than specifying the same file twice.</dd> 
 
<dd>Arguments may be given in any order before the input file(s).</dd> 
 
<dd>Process Flags:</dd></dl>
<p><b>--------</b></p>
<dl> 
<dt><b>--chrom</b> &lt;chromosome&gt;</dt> 
<dd>Jump to and process data for given &lt;chromosome&gt; only.</dd> 
<dt><b>--delim</b> &lt;delim&gt;</dt> 
<dd>Change output delimiter from '|' to &lt;delim&gt; between columns (e.g. '\t').</dd> 
<dt><b>--ec</b></dt> 
<dd>Error check all input files (slower).</dd> 
<dt><b>--faster</b></dt> 
<dd>(advanced) Strong input assumptions are made. Compatible with: <b>--bp-ovr</b>, <b>--range</b>, <b>--fraction-both</b>, and <b>--exact</b> overlap options only.</dd> 
<dt><b>--header</b></dt> 
<dd>Accept headers (VCF, GFF, SAM, BED, WIG) in any input file.</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message and exit successfully.</dd> 
<dt><b>--min-memory</b></dt> 
<dd>Minimize memory usage (slower).</dd> 
<dt><b>--multidelim</b> &lt;delim&gt;</dt> 
<dd>Change delimiter of multi-value output columns from ';' to &lt;delim&gt;.</dd> 
<dt><b>--prec</b> &lt;int&gt;</dt> 
<dd>Change the post-decimal precision of scores to &lt;int&gt;. 0 &lt;= &lt;int&gt;.</dd> 
<dt><b>--sci</b></dt> 
<dd>Use scientific notation for score outputs.</dd> 
<dt><b>--skip-unmapped</b></dt> 
<dd>Print no output for a row with no mapped elements.</dd> 
<dt><b>--sweep-all</b></dt> 
<dd>Ensure &lt;map-file&gt; is read completely (helps to prevent broken pipes).</dd> 
<dt><b>--unmapped-val</b> &lt;val&gt;</dt> 
<dd>Print &lt;val&gt; on unmapped <b>--echo-map</b>* and <b>--min</b>/max-element* operations. The default is to print nothing.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program information.</dd> 
<dt>Overlap Options (At most, one may be selected.</dt> 
<dd>By default, <b>--bp-ovr</b> 1 is used):</dd>
</dl>
<p><b>--------</b></p>
<dl> 
<dt><b>--bp-ovr</b> &lt;int&gt;</dt> 
<dd>Require &lt;int&gt; bp overlap between elements of input files.</dd> 
<dt><b>--exact</b></dt> 
<dd>First 3 fields from &lt;map-file&gt; must be identical to &lt;ref-file&gt;'s.</dd> 
<dt><b>--fraction-both</b> &lt;val&gt;</dt> 
<dd>Both <b>--fraction-ref</b> &lt;val&gt; and <b>--fraction-map</b> &lt;val&gt; must be true to qualify as overlapping. Expect 0 &lt; val &lt;= 1.</dd> 
<dt><b>--fraction-either</b> &lt;val&gt;</dt> 
<dd>Either <b>--fraction-ref</b> &lt;val&gt; or <b>--fraction-map</b> &lt;val&gt; must be true to qualify as overlapping. Expect 0 &lt; val &lt;= 1.</dd> 
<dt><b>--fraction-map</b> &lt;val&gt;</dt> 
<dd>The fraction of the element's size from &lt;map-file&gt; that must overlap the element in &lt;ref-file&gt;. Expect 0 &lt; val &lt;= 1.</dd> 
<dt><b>--fraction-ref</b> &lt;val&gt;</dt> 
<dd>The fraction of the element's size from &lt;ref-file&gt; that must overlap an element in &lt;map-file&gt;. Expect 0 &lt; val &lt;= 1.</dd> 
<dt><b>--range</b> &lt;int&gt;</dt> 
<dd>Grab &lt;map-file&gt; elements within &lt;int&gt; bp of &lt;ref-file&gt;'s element, where 0 &lt;= int. <b>--range</b> 0 is an alias for <b>--bp-ovr</b> 1.</dd> 
<dt>Operations:</dt> 
<dd>(Any number of operations may be used any number of times.)</dd>
</dl>
<p><b>----------</b></p>
<dl> 
 
<dd>SCORE:</dd> 
 
<dd>&lt;ref-file&gt; must have at least 3 columns and &lt;map-file&gt; 5 columns.</dd>
</dl>
<dl> 
<dt><b>--cv</b></dt> 
<dd>The result of <b>--stdev</b> divided by the result of <b>--mean</b>.</dd> 
<dt><b>--kth</b> &lt;val&gt;</dt> 
<dd>Generalized median. Report the value, x, such that the fraction &lt;val&gt; of overlapping elements' scores from &lt;map-file&gt; is less than x, and the fraction 1-&lt;val&gt; of scores is greater than x. 0 &lt; val &lt;= 1.</dd> 
<dt><b>--mad</b> &lt;mult=1&gt;</dt> 
<dd>The median absolute deviation of overlapping elements in &lt;map-file&gt;. Multiply mad score by &lt;mult&gt;. 0 &lt; mult, and mult is 1 by default.</dd> 
<dt><b>--max</b></dt> 
<dd>The highest score from overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--max-element</b></dt> 
<dd>A (non-random) highest-scoring and overlapping element in &lt;map-file&gt;.</dd> 
<dt><b>--max-element-rand</b></dt> 
<dd>A random highest-scoring and overlapping element in &lt;map-file&gt;.</dd> 
<dt><b>--mean</b></dt> 
<dd>The average score from overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--median</b></dt> 
<dd>The median score from overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--min</b></dt> 
<dd>The lowest score from overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--min-element</b></dt> 
<dd>A (non-random) lowest-scoring and overlapping element in &lt;map-file&gt;.</dd> 
<dt><b>--min-element-rand</b></dt> 
<dd>A random lowest-scoring and overlapping element in &lt;map-file&gt;.</dd> 
<dt><b>--stdev</b></dt> 
<dd>The square root of the result of <b>--variance</b>.</dd> 
<dt><b>--sum</b></dt> 
<dd>Accumulated scores from overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--tmean</b> &lt;low&gt; &lt;hi&gt;</dt> 
<dd>The mean score from overlapping elements in &lt;map-file&gt;, after ignoring the bottom &lt;low&gt; and top &lt;hi&gt; fractions of those scores. 0 &lt;= low &lt;= 1. 0 &lt;= hi &lt;= 1. low+hi &lt;= 1.</dd> 
<dt><b>--variance</b></dt> 
<dd>The variance of scores from overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--wmean</b></dt> 
<dd>Weighted mean, scaled in proportion to the coverage of the &lt;ref-file&gt; element by each overlapping &lt;map-file&gt; element.</dd>
</dl>
<p><b>----------</b></p>
<dl> 
 
<dd>NON-SCORE:</dd> 
 
<dd>&lt;ref-file&gt; must have at least 3 columns. For <b>--echo-map-id</b>/echo-map-id-uniq, &lt;map-file&gt; must have at least 4 columns. For <b>--echo-map-score</b>, &lt;map-file&gt; must have at least 5 columns. For all others, &lt;map-file&gt; requires at least 3 columns.</dd>
</dl>
<dl> 
<dt><b>--bases</b></dt> 
<dd>The total number of overlapping bases from &lt;map-file&gt;.</dd> 
<dt><b>--bases-uniq</b></dt> 
<dd>The number of distinct bases from &lt;ref-file&gt;'s element covered by overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--bases-uniq-f</b></dt> 
<dd>The fraction of distinct bases from &lt;ref-file&gt;'s element covered by overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--count</b></dt> 
<dd>The number of overlapping elements in &lt;map-file&gt;.</dd> 
<dt><b>--echo</b></dt> 
<dd>Print each line from &lt;ref-file&gt;.</dd> 
<dt><b>--echo-map</b></dt> 
<dd>List all overlapping elements from &lt;map-file&gt;.</dd> 
<dt><b>--echo-map-id</b></dt> 
<dd>List IDs from all overlapping &lt;map-file&gt; elements.</dd> 
<dt><b>--echo-map-id-uniq</b></dt> 
<dd>List unique IDs from overlapping &lt;map-file&gt; elements.</dd> 
<dt><b>--echo-map-range</b></dt> 
<dd>Print genomic range of overlapping elements from &lt;map-file&gt;.</dd> 
<dt><b>--echo-map-score</b></dt> 
<dd>List scores from overlapping &lt;map-file&gt; elements.</dd> 
<dt><b>--echo-map-size</b></dt> 
<dd>List the full length of every overlapping element.</dd>
</dl>
<p><b>--echo-overlap-size</b> List lengths of overlaps.</p>
<dl> 
<dt><b>--echo-ref-name</b></dt> 
<dd>Print the first 3 fields of &lt;ref-file&gt; using chrom:start-end format.</dd> 
<dt><b>--echo-ref-row-id</b></dt> 
<dd>Print 'id-' followed by the line number of &lt;ref-file&gt;.</dd> 
<dt><b>--echo-ref-size</b></dt> 
<dd>Print the length of each line from &lt;ref-file&gt;.</dd> 
<dt><b>--indicator</b></dt> 
<dd>Print 1 if there exists an overlapping element in &lt;map-file&gt;, 0 otherwise.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>bedmap</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>bedmap</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info bedmap</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
