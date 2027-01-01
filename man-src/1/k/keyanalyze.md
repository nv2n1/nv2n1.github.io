---
title: "keyanalyze(1)"
name: "keyanalyze"
section: "1"
letter: "k"
url: "/docs/linux/man/1-keyanalyze/"
description: "keyanalyze – Web of Trust analysis"
---

<p>keyanalyze – Web of Trust analysis</p>
 <h2>SYNTAX</h2>
<p><b>keyanalyze</b> [ <b>-h1</b> ] [ <b>-i</b> <i>infile</i> ] [ <b>-o</b> <i>outdir</i> ]</p>
 <h2>DESCRIPTION</h2>
<p><i>keyanalyze</i> analyses the web of trust within a group of keys. It takes preprocessed keys as input (see <b>process_keys</b>(1)) and produces an output directory full of statistics about the keys.</p>
<p>Usually called like <br/> $ pgpring -S -k ./keyring.gpg | process_keys &gt; preprocess.keys <br/> $ keyanalyze</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> infile</i></dt> 
<dd>Read from <i>infile</i> instead of <b>preprocess.keys</b>.</dd> 
<dt><b>-o</b><i> outdir</i></dt> 
<dd>Put the results in <i>outdir</i> instead of <b>output/</b>. The directory will be created if it does not already exist.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help.</dd> 
<dt><b>-1</b></dt> 
<dd>Per default, <b>keyanalyze</b> writes the output into subdirectories named after the first two characters of the key ID. This options disables this; useful for small keyrings.  </dd>
</dl> <h2>AUTHORS</h2>
<p>M. Drew Streib &lt;dtype@dtype.org&gt;, <br/> Thomas Roessler &lt;roessler@does-not-exist.org&gt;, <br/> Hal J. Burch &lt;hburch@halport.lumeta.com&gt;, <br/> Matt Kraai &lt;kraai@alumni.carnegiemellon.edu&gt;, <br/> Steve Langasek &lt;vorlon@netexpress.net&gt;, <br/> Matthew Wilcox &lt;matthew@wil.cx&gt;</p>
