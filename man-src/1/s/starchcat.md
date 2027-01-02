---
title: "starchcat(1)"
name: "starchcat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starchcat/"
description: "starchcat – manual page for starchcat 2.4.42+dfsg"
---

<p>starchcat – manual page for starchcat 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>starchcat</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd>
</dl>
<dl> 
<dt>version:</dt> 
<dd>2.4.42 (typical)</dd> 
<dt>authors:</dt> 
<dd>Alex Reynolds and Shane Neph</dd>
</dl>
<p>USAGE: starchcat [ <b>--note=</b>&quot;...&quot; ]</p>
<dl> 
 
<dd>[ <b>--bzip2</b> | <b>--gzip</b> ] [ <b>--omit-signature</b> ] [ <b>--report-progress</b>=<i>N</i> ] &lt;starch-file-1&gt; [&lt;starch-file-2&gt; ...]</dd> 
 
<dd>* At least one lexicographically-sorted, headerless starch archive is</dd> 
 
<dd>required.</dd> 
 
<dd>* While two or more inputs make sense for a multiset union operation, you</dd> 
 
<dd>can starchcat one file in order to update its metadata, recompress it with a different backend method, or add a note annotation.</dd> 
 
<dd>* Compressed data are sent to standard output. Use the '&gt;' operator to</dd> 
 
<dd>redirect to a file.</dd> 
 
<dd>Process Flags <b>--------------------------------------------------------------------------</b> <b>--note=</b>&quot;foo bar...&quot; Append note to output archive metadata (optional).</dd>
</dl>
<dl> 
<dt><b>--bzip2</b> | <b>--gzip</b></dt> 
<dd>Specify backend compression type (optional, default is bzip2).</dd> 
<dt><b>--omit-signature</b></dt> 
<dd>Skip generating per-chromosome data integrity signature (optional, default is to generate signature).</dd> 
<dt><b>--report-progress</b>=<i>N</i></dt> 
<dd>Report compression progress every N elements per chromosome to standard error stream (optional)</dd> 
<dt><b>--version</b></dt> 
<dd>Show binary version.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>starchcat</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>starchcat</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info starchcat</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
