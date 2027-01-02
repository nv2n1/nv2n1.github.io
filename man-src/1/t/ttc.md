---
title: "ttc(1)"
name: "ttc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttc/"
description: "ttc – show fonts in a ttc"
---

<p>ttc – show fonts in a ttc</p> <h2>SYNOPSIS</h2>
<p>ttc [options] [file ...]</p><pre><code> Options:
   --with-filename  -H  includes filename
   --ident              shows identification
   --help               shows a brief help message and exits
   --man                shows full documentation and exits
   --verbose            provides more verbose information
   --quiet              runs as silently as possible</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--with-filename</b> <b>-H</b></dt> 
<dd>Include the filename in the output. This is default if there is more than one file to process.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--ident</b></dt> 
<dd>Prints program identification.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Provides more verbose information. This option may be repeated to increase verbosity.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppresses all non-essential information.</dd> 
<dt><i>file</i></dt> 
<dd>The input file(s) to process, if any.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>This program</b> will read the given ttc file(s) and lists the fonts contained.</p>
<p>The output contains per font:</p>

<pre> - the index of the font
 - PS= its PostScript name
 - fam= the family name
 - sub= the subfamily (style)
</pre> <h2>EXAMPLE</h2>
<pre>    ttc -H Times.ttc
    Times.ttc:
     1: PS=&quot;Times-Roman&quot;      fam=&quot;Times&quot; sub=&quot;Regular&quot;
     2: PS=&quot;Times-Bold&quot;       fam=&quot;Times&quot; sub=&quot;Bold&quot;
     3: PS=&quot;Times-Italic&quot;     fam=&quot;Times&quot; sub=&quot;Italic&quot;
     4: PS=&quot;Times-BoldItalic&quot; fam=&quot;Times&quot; sub=&quot;Bold Italic&quot;
</pre>
