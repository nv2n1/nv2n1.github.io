---
title: "bed2sga(1)"
name: "bed2sga"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bed2sga/"
description: "bed2sga – Convert BED format into SGA format."
---

<p>bed2sga – Convert BED format into SGA format.</p> <h2>SYNOPSIS</h2>
<pre><code>bed2sga [options] [-s &lt;s_assembly (e.g. hg19)&gt;] [&lt;] &lt;BED file|stdin&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>- version 1.5.5 where options are:</dd>
</dl>
<dl> 
<dt><b>-d</b>|--debug</dt> 
<dd>Produce Debug information</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Show this Help text</dd> 
<dt><b>-i</b>|--db &lt;path&gt;</dt> 
<dd>Use &lt;path&gt; to locate the assembly-specific chr_NC_gi file [default is: $HOME/db/genome]</dd> 
<dt><b>-f</b>|--feature &lt;ft&gt;</dt> 
<dd>Set Feature name &lt;ft&gt;</dd> 
<dt><b>-s</b>|--species &lt;spec&gt;</dt> 
<dd>Assembly &lt;spec&gt; (i.e hg19)</dd> 
<dt><b>-c</b>|--center</dt> 
<dd>Generate a Centered SGA file</dd> 
<dt><b>-u</b>|--unoriented</dt> 
<dd>Generate an unoriented SGA file</dd> 
<dt><b>-r</b>|--regional</dt> 
<dd>Generate a 2-line[+/-] SGA file representing BED regions (e.g. RepeatMasker regions)</dd> 
<dt><b>-e</b>|--extend &lt;f1,f2,...&gt;</dt> 
<dd>Produce an extended SGA file with additional fields specified by a comma-separated list of BED column numbers (from 1 to n)</dd> 
<dt><b>--useScore</b></dt> 
<dd>Use the BED 'score' field (#5) to set the SGA 'count' field</dd> 
<dt><b>--useSigVal</b></dt> 
<dd>Use the BED 'Signal Value' field (#7) to set the SGA 'count' field [This option is only valid for ENCODE narrowPeak]</dd> 
<dt><b>--narrowPeak</b></dt> 
<dd>Use this option for ENCODE narrowPeak format [Options <b>--useScore</b>, <b>-c</b>, and <b>-u</b> are ignored]</dd>
<dd>Convert BED format into SGA format.</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
