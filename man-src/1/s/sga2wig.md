---
title: "sga2wig(1)"
name: "sga2wig"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga2wig/"
description: "sga2wig – Convert SGA format into Wiggle Track format"
---

<p>sga2wig – Convert SGA format into Wiggle Track format</p> <h2>SYNOPSIS</h2>
<pre><code>sga2wig [options] [&lt;] &lt;SGA file|stdin&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-d</b>|--debug</dt> 
<dd>Produce Debug information</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this Help text</dd> 
<dt><b>-i</b>|--db &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate the chr_NC_gi and chr_size files [default is: $HOME/db/genome]</dd> 
<dt><b>-o</b>|--format &lt;0|1&gt;</dt> 
<dd>Set Wiggle Track data format: variableStep[def=0]/fixedStep[1]</dd> 
<dt><b>-n</b>|--chrnb</dt> 
<dd>&lt;int&gt; Chromosome number [def: 0 (all chromosomes)]</dd> 
<dt><b>-b</b>|--start</dt> 
<dd>&lt;int&gt; Chromosome start [def: <b>-1</b> (entire chromosome)]</dd> 
<dt><b>-e</b>|--end</dt> 
<dd>&lt;int&gt; Chromosome end [def: <b>-1</b> (entire chromosome)]</dd> 
<dt><b>-c</b>|--coff</dt> 
<dd>&lt;int&gt; Count cut-off for the SGA input file [def=99999]</dd> 
<dt><b>-s</b>|--span</dt> 
<dd>&lt;int&gt; Wiggle Track Span(<i>/stepInterval</i>) parameter [def=150]</dd>
<dd>For fixedStep data format, it defines the step parameter</dd></dl>
<dl> 
<dt><b>-f</b>|--norm</dt> 
<dd>&lt;int&gt; Normalization factor for total tag counts within step intervals [def=0]</dd>
<dd>This option is only valid for fixedStep data format</dd></dl>
<dl> 
<dt><b>--peakf</b></dt> 
<dd>Indicate that the The SGA input file represents a peak file [i.e. coordinates are peak centers] In such case, the span range begins upstream of [span=]150 bp chromosome position specified, and ends [span=]150 bp downstream</dd> 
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
<dd>Display mode: [def=full|dense|hide]</dd>
<dd>Convert SGA format into Wiggle Track format (WIG). WIG format is line-oriented, and is composed of declaration lines and data lines.</dd> 
 
<dd>- variableStep is for data with irregular intervals between new data points.</dd> 
 
<dd>It begins with a declaration line and is followed by two columns containing chromosome positions and data values:</dd></dl>
<dl> 
<dt>variableStep</dt> 
<dd>chrom=chrN [span=windowSize]</dd> 
<dt>chromStartA</dt> 
<dd>dataValueA</dd> 
<dt>chromStartB</dt> 
<dd>dataValueB</dd> 
<dt>... etc ...</dt> 
<dd>... etc ...</dd>
<dd>- fixedStep is for data with regular intervals between new data values.</dd> 
 
<dd>It begins with a declaration line and is followed by a single column of data values:</dd></dl>
<dl> 
<dt>fixedStep</dt> 
<dd>chrom=chrN start=position step=stepInterval [span=windowSize = stepInterval]</dd>
<dd>dataValue1 dataValue2 ... etc ...</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
