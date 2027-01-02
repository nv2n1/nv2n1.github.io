---
title: "ambix-deinterleave(1)"
name: "ambix-deinterleave"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ambix-deinterleave/"
description: "ambix-deinterleave – AMBIsonics eXchange utility"
---

<p>ambix-deinterleave – AMBIsonics eXchange utility</p> <h2>SYNOPSIS</h2>
<pre><code>ambix-deinterleave [options] infile</code></pre><h2>DESCRIPTION</h2>
<p>Split an ambix file into several mono files</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version info</dd> 
<dt><b>-p</b>, <b>--prefix</b> &lt;PREFIX&gt;</dt> 
<dd>output prefix (default: '&lt;infilename&gt;-')</dd> 
<dt><b>-s</b>, <b>--suffix</b> &lt;SUFFIX&gt;</dt> 
<dd>output suffix (default: '')</dd> 
<dt><b>-f</b>, <b>--format</b> &lt;FMT&gt;</dt> 
<dd>output format (WAV, CAFF)</dd>
</dl>
<p>This splits an ambix file into several mono files, naming them according to prefix, suffix and format: If infile is 'FieldRecording.caf', this will extract audio data into</p>
<dl> 
 
<dd>- 'FieldRecording-ambi000.wav' - 'FieldRecording-ambi001.wav' - ... - 'FieldRecording-extra000.wav' - ...</dd>
</dl>
<p>Home page: http://ambisonics.iem.at/xchange/format</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at: https://git.iem.at/ambisonics/libambix</p>
