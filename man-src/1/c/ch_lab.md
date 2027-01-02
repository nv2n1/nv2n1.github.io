---
title: "ch_lab(1)"
name: "ch_lab"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch_lab/"
description: "ch_lab – change/copy label files"
---

<p><code>ch_lab</code> – change/copy label files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ch_lab</code></td> <td>[<code>-S</code> <var>frame spacing</var>] [<code>-start</code> <var>time</var>] [<code>-end</code> <var>time</var>] [<code>-ext</code> <var>file extension</var>] [<code>-extract</code> <var>file</var>] [<code>-extend</code> <var>time</var>] [<code>-f</code> <var>sample frequency</var>] [<code>-lf</code> <var>sample frequency</var>] [<code>-itype</code> <var>file type</var>] [<code>-key</code> <var>key file</var>] [<code>-lablist</code> <var>list of labels</var>] [<code>-length</code> <var>time</var>] [<code>-map</code> <var>map file</var>] [<code>-name</code> <var>feature name</var>] [<code>-class</code> <var>class</var>] [<code>-o</code> <var>output file</var>] [<code>-otype</code> <var>file type</var>] [<code>-pad</code> <var>high</var> | <var>low</var>] [<code>-pos</code> <var>list of labels</var>] [<code>-q</code> <var>timestep</var>] [<code>-range</code> <var>range</var>] [<code>-sed</code> <var>sed file</var>] [fl shift <var>time delta</var>] [<code>-style</code> <var>output stype</var>] [<code>-vocab</code> <var>vocab file</var>] [<code>-verify</code>] [<code>-nopath</code>] [<code>-base</code>] [<code>-combine</code>] [<code>-divide</code>] [<code>-h</code>] <var>input files ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ch_lab</code> copies from one or more input label files to an output label file, optionally performing various operations along the way.</p>
<p>The following option flags are recognized:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Print a summary of usage to standard output.</dd> 
<dt><code>-S</code> <var>frame spacing</var></dt> 
<dd>frame spacing of output</dd> 
<dt><code>-start</code> <var>time</var></dt> 
<dd>start time, in seconds, for label extraction</dd> 
<dt><code>-end</code> <var>time</var></dt> 
<dd>end time, in seconds, for label extraction</dd> 
<dt><code>-ext</code> <var>file extension</var></dt> 
<dd>filename extension to use for multiple output files</dd> 
<dt><code>-extract</code> <var>file</var></dt> 
<dd>extract a single file from a list of files</dd> 
<dt><code>-extend</code> <var>time</var></dt> 
<dd>extend track file by <var>time</var> seconds beyond label file</dd> 
<dt><code>-f</code> <var>sample frequency</var></dt> 
<dd>sample frequency of label file</dd> 
<dt><code>-lf</code> <var>sample frequency</var></dt> 
<dd>sample frequency for labels</dd> 
<dt><code>-itype</code> <var>file type</var></dt> 
<dd>type of input label file: esps htk ogi</dd> 
<dt><code>-key</code> <var>key file</var></dt> 
<dd>key label file</dd> 
<dt><code>-lablist</code> <var>list</var></dt> 
<dd>list of labels to be considered as blank</dd> 
<dt><code>-length</code> <var>time</var></dt> 
<dd>length of track produced, in seconds</dd> 
<dt><code>-map</code> <var>map file</var></dt> 
<dd>label mapping file</dd> 
<dt><code>-name</code> <var>feature name</var></dt> 
<dd>eg. Fo Phoneme</dd> 
<dt><code>-class</code> <var>class</var></dt> 
<dd>name of class defined in op file</dd> 
<dt><code>-o</code> <var>output file</var></dt> 
<dd>output file name</dd> 
<dt><code>-otype</code> <var>file type</var></dt> 
<dd>output file type: xmg, ascii, esps, htk</dd> 
<dt><code>-pad</code> <var>high</var> | <var>low</var></dt> 
<dd>pad with high or low values</dd> 
<dt><code>-pos</code> <var>list</var></dt> 
<dd>list of labels to be regarded as 'pos'</dd> 
<dt><code>-q</code> <var>timestep</var></dt> 
<dd>quantize label timings to nearst value</dd> 
<dt><code>-range</code> <var>range</var></dt> 
<dd>difference between high and low values</dd> 
<dt><code>-sed</code> <var>sed file</var></dt> 
<dd>perform regex editing using sed file</dd> 
<dt>fl shift <var>time delta</var></dt> 
<dd>shift the times of the labels</dd> 
<dt><code>-style</code> <var>output style</var></dt> 
<dd>output style e.g. track</dd> 
<dt><code>-vocab</code> <var>file</var></dt> 
<dd>file containing list of words in vocabulary</dd> 
<dt><code>-verify</code></dt> 
<dd>check that only labels in vocab file are in label file</dd> 
<dt><code>-nopath</code></dt> 
<dd>ignore pathnames when searching label lists</dd> 
<dt><code>-base</code></dt> 
<dd>use base filenames for lists of label files</dd> 
<dt><code>-combine</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>-divide</code></dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>ch_wave(1) ch_track(1)</p>
