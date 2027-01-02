---
title: "ecofind(1)"
name: "ecofind"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecofind/"
description: "ecofind – searching for taxonomic and rank and taxonomy id for given regular expression patterns"
---

<p>ecofind – searching for taxonomic and rank and taxonomy id for given regular expression patterns</p> <h2>DESCRIPTION</h2>
<p>ecoPCR is an electronic PCR software developed by LECA and Helix-Project. It helps to estimate Barcode primers quality.</p>
<p>This program belongs to the exoPCR package.</p> <h2>SYNOPSIS</h2>
<pre><code>ecofind [options] &lt;patterns&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> : [A]ll enable the search on all alternative names and not only scientific names.</dt> 
 
<dt><b>-d</b> : [D]atabase containing the taxonomy.</dt> 
<dd>To match the expected format, the database has to be formatted first by the ecoPCRFormat.py program located in the tools directory. Write the database radical without any extension.</dd> 
<dt><b>-h</b> : [H]elp - print &lt;this&gt; help</dt> 
 
<dt><b>-l</b> : [L]ist all taxonomic rank available for <b>-r</b> option</dt> 
 
<dt><b>-P</b> : [P]ath : add a column containing the full path for each displayed taxon</dt> 
 
<dt><b>-p</b> : [P]arents : specifying this option displays all parental tree's information for the given taxid.</dt> 
 
<dt><b>-r</b> : [R]estrict to given taxonomic rank</dt> 
 
<dt><b>-s</b> : [S]ons: specifying this option displays all subtree's information for the given taxid.</dt> 
 
<dt><b>-P</b> : Display taxonomic [P]ath as supplementary column in output</dt> 
 
<dt>arguments:</dt> 
<dd>&lt;taxon&gt; name pattern bearing regular expressions</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://www.grenoble.prabi.fr/trac/ecoPCR/</p>
