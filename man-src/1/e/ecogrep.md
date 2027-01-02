---
title: "ecogrep(1)"
name: "ecogrep"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecogrep/"
description: "ecogrep – filtering ecoPCR result based on taxonomic id filter and regular expression pattern"
---

<p>ecogrep – filtering ecoPCR result based on taxonomic id filter and regular expression pattern</p> <h2>SYNOPSIS</h2>
<pre><code>ecogrep [options] filename</code></pre><h2>DESCRIPTION</h2>
<p>ecoPCR is an electronic PCR software developed by LECA and Helix-Project. It helps to estimate Barcode primers quality.</p>
<p>This program belongs to the exoPCR package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b> : [FIRST] : compare the given pattern with direct strand oligonucleotide</dt> 
 
<dt><b>-2</b></dt> 
<dd>: [SECOND] : compare the given pattern with reverse strand oligonucleotide</dd> 
<dt><b>-d</b></dt> 
<dd>: [D]atabase containing taxonomic information</dd> 
<dt><b>-e</b></dt> 
<dd>: [E]rrors : max error allowed in pattern match (option-1, <b>-2</b> and <b>-p</b>) (0 by default)</dd> 
<dt><b>-p</b></dt> 
<dd>: [P]attern : oligonucleotide pattern</dd> 
<dt><b>-h</b></dt> 
<dd>: [H]elp : print &lt;this&gt; help</dd> 
<dt><b>-i</b></dt> 
<dd>: [I]gnore subtree under given taxonomic id</dd> 
<dt><b>-r</b></dt> 
<dd>: [R]estrict search to subtree under given taxomic id</dd> 
<dt><b>-v</b></dt> 
<dd>: in[V]ert the sense of matching, to select non-matching lines.</dd> 
<dt>argument:</dt> 
<dd>ecoPCR output file name</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://www.grenoble.prabi.fr/trac/ecoPCR/</p>
