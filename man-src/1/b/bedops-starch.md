---
title: "bedops-starch(1)"
name: "bedops-starch"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bedops-starch/"
description: "bedops-starch – manual page for bedops-starch 2.4.42+dfsg"
---

<p>bedops-starch – manual page for bedops-starch 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>starch</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd> 
 
<dd>binary version: 2.4.42 (typical) (creates archive version: 2.2.0) authors: Alex Reynolds and Shane Neph</dd>
</dl>
<p>USAGE: starch [ <b>--note=</b>&quot;foo bar...&quot; ]</p>
<dl> 
 
<dd>[ <b>--bzip2</b> | <b>--gzip</b> ] [ <b>--omit-signature</b> ] [ <b>--report-progress</b>=<i>N</i> ] [ <b>--header</b> ] [ &lt;unique-tag&gt; ] &lt;bed-file&gt;</dd> 
 
<dd>* BED input must be sorted lexicographically (e.g., using BEDOPS sort-bed). * Please use '-' to indicate reading BED data from standard input. * Output must be directed to a regular file. * The bzip2 compression type makes smaller archives, while gzip extracts</dd> 
 
<dd>faster.</dd> 
 
<dd>Process Flags <b>--------------------------------------------------------------------------</b> <b>--note=</b>&quot;foo bar...&quot; Append note to output archive metadata (optional).</dd>
</dl>
<dl> 
<dt><b>--bzip2</b> | <b>--gzip</b></dt> 
<dd>Specify backend compression type (optional, default is bzip2).</dd> 
<dt><b>--omit-signature</b></dt> 
<dd>Skip generating per-chromosome data integrity signature (optional, default is to generate signature).</dd> 
<dt><b>--report-progress</b>=<i>N</i></dt> 
<dd>Report compression progress every N elements per chromosome to standard error stream (optional)</dd> 
<dt><b>--header</b></dt> 
<dd>Support BED input with custom UCSC track, SAM or VCF headers, or generic comments (optional).</dd> 
<dt>&lt;unique-tag&gt;</dt> 
<dd>Optional. Specify unique identifier for transformed data.</dd> 
<dt><b>--version</b></dt> 
<dd>Show binary version.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>bedops-starch</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>bedops-starch</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info bedops-starch</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
