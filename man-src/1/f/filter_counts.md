---
title: "filter_counts(1)"
name: "filter_counts"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filter_counts/"
description: "filter_counts – read a ChIP-seq data file and filters out all read counts"
---

<p>filter_counts – read a ChIP-seq data file and filters out all read counts</p> <h2>SYNOPSIS</h2>
<pre><code>filter_counts [options] [&lt;] &lt;SGA File&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help text</dd> 
<dt><b>-d</b></dt> 
<dd>Print debug information</dd> 
<dt><b>-f</b></dt> 
<dd>Feature defining the user-defined regions of interest (default=RMSK)</dd> 
<dt><b>-r</b></dt> 
<dd>Retain Mode on</dd>
<dd>The program reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA File&gt;) and filters out all read counts that occur within user-defined regions of interest, such as Repeat Mask regions (feature=RMSK). If 'Retain Mode' is on, it only retains those lines that are within the user-defined regions, in which case the annotation of the user-defined regions is added to the output SGA file.</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
