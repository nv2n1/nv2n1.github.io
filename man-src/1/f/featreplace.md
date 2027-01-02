---
title: "featreplace(1)"
name: "featreplace"
section: "1"
letter: "f"
url: "/docs/linux/man/1-featreplace/"
description: "featreplace – read a ChIP-seq data file and changes the name of the feature field"
---

<p>featreplace – read a ChIP-seq data file and changes the name of the feature field</p> <h2>SYNOPSIS</h2>
<pre><code>featreplace [options] -f &lt;feature name&gt; [&lt;] &lt;SGA File&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help text</dd> 
<dt><b>-d</b></dt> 
<dd>Print debug information</dd>
<dd>The program reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA File&gt;), and changes the name of the feature field according to the specified parameter &lt;feature name&gt; (by default &lt;feature name&gt;='FT').</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
