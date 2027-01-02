---
title: "sga2bed(1)"
name: "sga2bed"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga2bed/"
description: "sga2bed – Convert SGA format into BED format"
---

<p>sga2bed – Convert SGA format into BED format</p> <h2>SYNOPSIS</h2>
<pre><code>sga2bed [options] [&lt;] &lt;SGA file|stdin&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-d</b>|--debug</dt> 
<dd>Produce Debug information</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this Help text</dd> 
<dt><b>-i</b>|--db &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate the chr_NC_gi file [default is: $HOME/db/genome]</dd> 
<dt><b>-l</b>|--readlen &lt;len&gt;</dt> 
<dd>Set Read length &lt;len&gt; Unoriented SGA files are extended by +/-&lt;len&gt;/2</dd> 
<dt><b>-c</b>|--score &lt;score&gt;</dt> 
<dd>Normalisation factor for BED score field (5th) [score=1]</dd> 
<dt><b>-n</b>|--norm</dt> 
<dd>&lt;normf&gt; Normalisation factor for BED score field (7th) [normf=1]</dd> 
<dt><b>-e</b>|--extend f1:F1[,f2:F2] Set SGA optional field(s) f1(,f2,...) to BED field(s) F1,(F2,..)</dt> 
<dd>Fields are specified by column numbers Accepted BED field values are 4, 5, and 7 Except BED field 5 (score field), BED fields 4 and 7 can be used to set multiple extension values from SGA Fields 5 and 7 convert into numerical values whereas BED field 4 takes character strings as they are</dd> 
<dt><b>-r</b>|--nohdr</dt> 
<dd>BED format without annotation track header lines</dd> 
<dt><b>-x</b>|--expand</dt> 
<dd>Expand SGA lines into multiple BED lines</dd> 
<dt><b>--name</b> &lt;name&gt;</dt> 
<dd>Set name for track name field [def. name=SGA-feature]</dd> 
<dt><b>--desc</b> &lt;desc&gt;</dt> 
<dd>Set track description field [def. desc=&quot;ChIP-Seq Custom data&quot;]</dd> 
<dt><b>--color</b> &lt;col&gt;</dt> 
<dd>Define the track color in comma-separated RGB values [def. 100,100,100]</dd>
<dd>Convert SGA format into BED format.</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
