---
title: "bed2bed_display(1)"
name: "bed2bed_display"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bed2bed_display/"
description: "bed2bed_display – Convert BED file to BED format suitable for displaying ChIP-seq peaks."
---

<p>bed2bed_display – Convert BED file to BED format suitable for displaying ChIP-seq peaks.</p> <h2>SYNOPSIS</h2>
<pre><code>bed2bed_display [options] [-a &lt;min BED score&gt;] [-b &lt;max BED score&gt;] [&lt;] &lt;BED file|stdin&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-d</b>|--debug</dt> 
<dd>Produce Debug information</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this Help text</dd> 
<dt><b>-f</b>|--feature &lt;ft&gt;</dt> 
<dd>Set Feature name &lt;ft&gt;</dd> 
<dt><b>-o</b>|--oformat &lt;1|2&gt;</dt> 
<dd>Set output Format (1:BED[Def] 2:BedGraph)</dd> 
<dt><b>--name</b> &lt;name&gt;</dt> 
<dd>Set name for track name field [def. name=SGA-feature]</dd> 
<dt><b>--desc</b> &lt;desc&gt;</dt> 
<dd>Set track description field [def. desc=&quot;ChIP-Seq Custom data&quot;]</dd> 
<dt><b>--color</b> &lt;col&gt;</dt> 
<dd>Define the track color in comma-separated RGB values [def. 100,100,100]</dd> 
<dt><b>--autoscale</b></dt> 
<dd>&lt;on|off&gt; Data viewing paramenter: set auto-scale to UCSC data view [def=OFF]</dd> 
<dt><b>--always0</b></dt> 
<dd>&lt;on|off&gt; Data viewing paramenter: always include zero [def=OFF]</dd> 
<dt><b>--wfunction</b></dt> 
<dd>&lt;func&gt; Data viewing paramenter: windowing function [def=mean+whiskers|maximum|mean|minimum]</dd> 
<dt><b>--smoothing</b></dt> 
<dd>&lt;grade&gt; Data viewing paramenter: smoothing window [def=OFF[0], &lt;grade&gt;=0,2..16]</dd> 
<dt><b>--visibility</b> &lt;mode&gt;</dt> 
<dd>Display mode: [def=dense|full|hide] or [def=1|2|3]</dd>
<dd>Convert BED file to BED format suitable for displaying ChIP-seq peaks. Two formats are supported: 1) BED Track with Score field; 2) BedGraph. For BED track format, only the graphical parameter 'visibility' can be set.</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
