---
title: "countsga(1)"
name: "countsga"
section: "1"
letter: "c"
url: "/docs/linux/man/1-countsga/"
description: "countsga – read a ChIP-seq data file and computes the total number of tag counts"
---

<p>countsga – read a ChIP-seq data file and computes the total number of tag counts</p> <h2>SYNOPSIS</h2>
<pre><code>countsga [options] [&lt;] &lt;SGA File&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help text</dd> 
<dt><b>-d</b></dt> 
<dd>Print debug information</dd> 
<dt><b>-f</b></dt> 
<dd>Feature specifications [name [+|-]]</dd> 
<dt><b>-c</b></dt> 
<dd>Count Cut-off (default is 1)</dd>
<dd>The program reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA File&gt;), and computes the total number of tag counts as well as the total sequence length. The &lt;Feature&gt; parameter is a name that corresponds to the second field of the SGA file. It might optionally include the strand specification (+|-). If no feature is given then all input tags are processed.</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
