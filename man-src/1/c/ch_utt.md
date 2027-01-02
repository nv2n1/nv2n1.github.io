---
title: "ch_utt(1)"
name: "ch_utt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch_utt/"
description: "ch_utt – change/copy utterance file"
---

<p><code>ch_utt</code> – change/copy utterance file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ch_utt</code></td> <td>[<code>-h</code>] [<code>-f</code> <var>feature</var>] [<code>-o</code> <var>output file</var>] [<code>-otype</code> <code>-file</code> <code>-type</code>] [<code>-sysdir</code> <code>-directory</code>] <var>input file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ch_utt</code> copies an input utterance file to an output file, optionally changing its format or performing other operations along the way.</p>
<p>The following option flags are recognized:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Print a short summary of options to standard output</dd> 
<dt><code>-f</code> <var>feature</var></dt> 
<dd>Feature to use as item ID when merging utterances.</dd> 
<dt><code>-o</code> <var>output file</var></dt> 
<dd>Output file name</dd> 
<dt><code>-otype</code> <code>-file</code> <code>-type</code></dt> 
<dd>Output file type. For the full list of supported file formats, see the output of the <code>-h</code> option.</dd> 
<dt><code>-sysdir</code> <code>-directory</code></dt> 
<dd>Look for unqualified system entities in this directory</dd>
</dl> <h2>SEE ALSO</h2>
<p>ch_track(1) ch_lab(1)</p>
