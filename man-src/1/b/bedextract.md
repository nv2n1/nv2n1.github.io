---
title: "bedextract(1)"
name: "bedextract"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bedextract/"
description: "bedextract – manual page for bedextract 2.4.42+dfsg"
---

<p>bedextract – manual page for bedextract 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>bedextract</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd>
</dl>
<dl> 
<dt>version:</dt> 
<dd>2.4.42 (typical)</dd> 
<dt>authors:</dt> 
<dd>Shane Neph &amp; Alex Reynolds</dd>
<dd>Every input file must be sorted per sort-bed.</dd> 
 
<dd>USAGE:</dd></dl>
<dl> 
<dt>0) <b>--help</b> or <b>--version</b></dt> 
<dd>Print requested info and exit successfully</dd> 
<dt>1) <b>--list-chr</b> &lt;input.bed&gt;</dt> 
<dd>Print all unique chromosome names found in &lt;input.bed&gt;</dd> 
<dt>2) &lt;chromosome&gt; &lt;input.bed&gt;</dt> 
<dd>Retrieve all rows for chr8 with: bedextract chr8 &lt;input.bed&gt;</dd> 
<dt>3) &lt;query.bed&gt; &lt;target&gt;</dt> 
<dd>Grab elements from the &lt;query.bed&gt; that overlap elements in &lt;target&gt;. Same as</dd> 
<dt>`bedops <b>-e</b> 1 &lt;query.bed&gt; &lt;target&gt;`, except that this option fails silently</dt> 
<dd>if &lt;query.bed&gt; contains fully-nested BED elements. If no fully-nested element exists, bedextract can vastly improve upon the performance of bedops. &lt;target&gt; may be a BED or Starch file (with or without fully-nested elements). Using '-' for &lt;target&gt; indicates input (in BED format) comes from stdin.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>bedextract</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>bedextract</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info bedextract</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
