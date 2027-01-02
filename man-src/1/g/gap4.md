---
title: "gap4(1)"
name: "gap4"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gap4/"
description: "gap4 – Genome Assembly Program (part of staden package)"
---

<p>gap4 – Genome Assembly Program (part of staden package)</p> <h2>SYNOPSIS</h2>
<pre><code>gap4 [-ro] [-maxseq &lt;number&gt;] [-maxdb &lt;number&gt;] [-skip_notes] [DATABASE_NAME.V]</code></pre><h2>DESCRIPTION</h2>
<p>Gap4 is a Genome Assembly Program. The program contains all the tools that would be expected from an assembly program plus many unique features and a very easily used interface. The original version was described in Bonfield,J.K., Smith,K.F. and Staden,R. A new DNA sequence assembly program. Nucleic Acids Res. 24, 4992-4999 (1995)</p>
<p>Gap4 is very big and powerful. Everybody employs a subset of options and has their favourite way of accessing and using them. Although there is a lot of it, users are encouraged to go through the whole of the documentation once, just to discover what is possible, and the way that best suits their own work. At the very least, the whole of this introductory chapter should be read, as in the long run, it will save time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ro</b></dt> 
<dd>Read-only</dd> 
<dt><b>-maxseq</b> N</dt> 
<dd>Initial maximum total consensus length</dd> 
<dt><b>-maxdb</b> N</dt> 
<dd>Initial maximum number of contigs + readings</dd> 
<dt><b>-(no_)check</b></dt> 
<dd>(Do not) run Check Database upon DB open</dd> 
<dt><b>-(no_)exec_notes</b></dt> 
<dd>(Do not) execute OPEN/CLOS notes upon database open</dd> 
<dt><b>-(no_)rawdata_note</b></dt> 
<dd>(Do not) use RAWD note instead of RAWDATA env. variable</dd> 
<dt><b>-(no_)csel</b></dt> 
<dd>(Do not) start up the contig selector upon db open</dd> 
<dt><b>-display</b></dt> 
<dd>X Display to use</dd> 
<dt><b>-bitsize</b> N</dt> 
<dd>Specifies the aux file bitsize for new databases (32/64)</dd> 
<dt><b>-sync</b></dt> 
<dd>Use synchronous mode for display server (debugging)</dd> 
<dt><b>--</b></dt> 
<dd>End of argument list</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://staden.sourceforge.net/manual/gap4_unix_2.html</p>
