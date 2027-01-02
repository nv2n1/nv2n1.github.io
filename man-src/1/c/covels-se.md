---
title: "covels-SE(1)"
name: "covels-se"
section: "1"
letter: "c"
url: "/docs/linux/man/1-covels-se/"
description: "covels-SE – detection of transfer RNA genes in genomic sequence"
---

<p>covels-SE – detection of transfer RNA genes in genomic sequence</p> <h2>SYNOPSIS</h2>
<pre><code>covels [-options] &lt;CM file&gt; &lt;seqfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>covels - scan sequences for matches to an RNA covariance model</p>
<dl> 
 
<dd>version 2.4.4 (January 1996)</dd>
</dl> <h3>where options are:</h3>
<dl> 
<dt><b>-c</b></dt> 
<dd>: do complementary strand too</dd>
</dl>
<p><b>-g</b> &lt;fracGC&gt; : set background expected GC content (0.5 default)</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>: print short help and version info</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>: save hits in &lt;file&gt;</dd>
</dl>
<p><b>-t</b> &lt;thresh&gt; : set score reporting threshold</p>
<p><b>-w</b> &lt;window&gt; : set scanning window size</p>
<dl> 
 
<dd>CRASH PROTECTION OPTIONS:</dd>
</dl>
<p><b>-D</b> &lt;filename&gt; : save name of last sequence processed</p>
<dl> 
 
<dd>EXPERIMENTAL OPTIONS:</dd>
</dl>
<dl> 
<dt><b>-E</b></dt> 
<dd>: set epsilon for fast search</dd> 
<dt><b>-F</b></dt> 
<dd>: fast heuristic search</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
