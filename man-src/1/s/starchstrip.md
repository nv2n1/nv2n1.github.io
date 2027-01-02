---
title: "starchstrip(1)"
name: "starchstrip"
section: "1"
letter: "s"
url: "/docs/linux/man/1-starchstrip/"
description: "starchstrip – manual page for starchstrip 2.4.42+dfsg"
---

<p>starchstrip – manual page for starchstrip 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>starchstrip</p>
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
<p>USAGE: starchstrip [ <b>--include</b> | <b>--exclude</b> ] &lt;chromosome-list&gt; &lt;starch-file&gt;</p>
<dl> 
 
<dd>* Add either the <b>--include</b> or <b>--exclude</b> argument to filter the specified</dd> 
 
<dd>&lt;starch-file&gt; for chromosomes in &lt;chromosome-list&gt; for inclusion or exclusion, respectively. Note that you can only specify either inclusion or exclusion.</dd> 
 
<dd>* The &lt;chromosome-list&gt; argument is a comma-separated list of chromosome names</dd> 
 
<dd>to be included or excluded. This list is a *required* argument to either of the two <b>--include</b> and <b>--exclude</b> options.</dd> 
 
<dd>* The output is a Starch archive containing those chromosomes specified for inclusion</dd> 
 
<dd>or what chromosomes remain after exclusion from the original &lt;starch-file&gt;. A new metadata payload is appended to the output Starch archive.</dd> 
 
<dd>* The output is written to the standard output stream <b>--</b> use the output redirection</dd> 
 
<dd>operator to write the result to a regular file, e.g.:</dd> 
 
<dd>$ starchstrip --exclude chrA,chrB,chrC in.starch &gt; out.starch</dd> 
 
<dd>* If a specified chromosome is not in the input Starch archive, it will be ignored</dd> 
 
<dd>during processing.</dd> 
 
<dd>* Filtering simply copies over raw bytes from the input Starch archive and</dd> 
 
<dd>no extraction or recompression is performed. Use 'starchcat' to update the metadata, if new attributes are required.</dd> 
 
<dd>Process Flags <b>--------------------------------------------------------------------------</b> <b>--include</b> &lt;chromosome-list&gt; Include specified chromosomes from &lt;starch-file&gt;.</dd>
</dl>
<dl> 
<dt><b>--exclude</b> &lt;chromosome-list&gt;</dt> 
<dd>Exclude specified chromosomes from &lt;starch-file&gt;.</dd> 
<dt><b>--version</b></dt> 
<dd>Show binary version.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>starchstrip</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>starchstrip</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info starchstrip</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
