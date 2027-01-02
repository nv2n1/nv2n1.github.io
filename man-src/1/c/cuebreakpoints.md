---
title: "cuebreakpoints(1)"
name: "cuebreakpoints"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cuebreakpoints/"
description: "cuebreakpoints – report track breakpoints from a CUE or TOC file"
---

<p>cuebreakpoints – report track breakpoints from a CUE or TOC file</p> <h2>SYNOPSIS</h2>
<pre><code>cuebreakpoints [ { -i format | --input-format=format } { --append-gaps | --prepend-gaps | --split-gaps } ] [ file ... ]
cuebreakpoints -h | --help
cuebreakpoints -V | --version</code></pre><h2>DESCRIPTION</h2>
<p><b>cuebreakpoints</b> reports the track breakpoints found in CUE and TOC files, which are typically created by compact disc ripping software. The breakpoints are in a format usable by <b>shnsplit</b> (part of the shntool package).</p>
<p>Three approaches to track pregaps are available: append (to previous track), prepend (to succeeding track), and split (from both preceding and succeeding tracks). The split approach can result in up to twice as many breakpoints being reported as there are tracks on the disc.</p>
<p>The first track's pregap cannot be appended to the previous track, so it is prefixed to the track in both append and prepend modes. If you want the track without it, use the <b>--split-gaps</b> option.</p>
<p>If no filenames are specified, <b>cuebreakpoints</b> reads from standard input, and an input format option <i>must</i> be specified. If one or more filenames is provided, but the input format option is not specified, the input format will be guessed based on each file's suffix (e.g., <i>.cue</i> or <i>.toc</i>). This heuristic is case-insensitive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>displays a usage message and exits.</dd> 
<dt><b>-i</b> <i>format</i>, <b>--input-format=<i>format</i></b></dt> 
<dd>sets the expected format of the input file(s) to <i>format</i>, which must be either <b>cue</b> or <b>toc</b>.</dd> 
<dt><b>--append-gaps</b></dt> 
<dd>appends pregaps to the end of the previous track. This is the default.</dd> 
<dt><b>--prepend-gaps</b></dt> 
<dd>prefixes pregaps to the beginning of each subsequent track.</dd> 
<dt><b>--split-gaps</b></dt> 
<dd>separates pregaps from both the preceding and succeeding tracks.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>displays version information and exits.</dd>
</dl>
<p>If more than one of <b>--append-gaps</b>, <b>--prepend-gaps</b>, and <b>--split-gaps</b> are specified, all except the last encountered are ignored.</p> <h2>EXIT STATUS</h2>
<p><b>cuebreakpoints</b> exits with status zero if it successfully generates a report for each input file, and nonzero if there were problems.</p> <h2>AUTHOR</h2>
<p>Cuetools was written by Svend Sorensen. Branden Robinson contributed fixes and enhancements to the utilities and documentation.</p> <h2>SEE ALSO</h2>
<p><b>cueconvert</b>(1), <b>cueprint</b>(1)</p>
