---
title: "ch_track(1)"
name: "ch_track"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch_track/"
description: "ch_track – change/copy track file"
---

<p><code>ch_track</code> – change/copy track file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ch_track</code></td> <td>[<code>-h</code>] [<code>-itype</code> <var>file type</var>] [<code>-ctype</code> <var>contour type</var>] [<code>-s</code> <var>frame spacing</var>] [<code>-c</code> <var>channels</var>] [<code>-start</code> <var>time</var>] [<code>-end</code> <var>time</var>] [<code>-from</code> <var>frame</var>] [<code>-to</code> <var>frame</var>] [<code>-o</code> <var>file</var>] [<code>-otype</code> <var>file type</var>] [<code>-S</code> <var>frame spacing</var>] [<code>-info</code>] [<code>-track_names</code> <var>file</var>] [<code>-diff</code>] [<code>-delta</code> <var>length</var>] [<code>-sm</code> <var>time</var>] [<code>-smtype</code> <var>median</var> | <var>mean</var>] [<code>-style</code> <var>style</var>] [<code>-t</code> <var>threshold</var>] [<code>-neg</code> <var>label</var>] [<code>-pos</code> <var>label</var>] [<code>-pc</code> <var>longest</var> | <var>first</var>] <var>input file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ch_track</code> copies an input track file to an output track file, optionally performing various operations along the way.</p>
<p>The following option flags are recognized:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Print a short summary of options to standard output.</dd> 
<dt><code>-itype</code> <var>file type</var></dt> 
<dd>Input file type (optional). If no type is specified, type is automatically derived from the input file's header. The list of supported types may depend on your particular Speech Tools installation. For a full listing, see the output of the <code>-h</code> option.</dd> 
<dt><code>-ctype</code> <var>F0</var> | <var>track</var></dt> 
<dd>Contour type, either F0 (fundamental frequency) or track.</dd> 
<dt><code>-s</code> <var>time</var></dt> 
<dd>Frame spacing of input in seconds, for unheadered input file.</dd> 
<dt><code>-c</code> <var>channels</var></dt> 
<dd>Select a subset of channels (starting from 0). Tracks can have multiple channels. This option specifies a list of channel numbers which are to be used for processing.</dd> 
<dt><code>-start</code> <var>time</var></dt> 
<dd>Extract track starting at this time, specified in seconds.</dd> 
<dt><code>-end</code> <var>time</var></dt> 
<dd>Extract track ending at this time, specified in seconds.</dd> 
<dt><code>-from</code> <var>frame</var></dt> 
<dd>Extract track starting at this offset, specified in frames.</dd> 
<dt><code>-to</code> <var>frame</var></dt> 
<dd>Extract track ending at this offset, specified in frames.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Filename to write output to. Defaults to standard output.</dd> 
<dt><code>-otype</code> <var>file type</var></dt> 
<dd>Output file type. If unspecified, ascii is assumed. For the full list of supported types, see the output of the <code>-h</code> option.</dd> 
<dt><code>-S</code> <var>time</var></dt> 
<dd>Frame spacing of output in seconds. If this is different from the input spacing, the contour will be resampled.</dd> 
<dt><code>-info</code></dt> 
<dd>Print information about the input file and its headers. This option gives useful information such as file length, file type, and channel names. No other actions are taken, and no output file produced.</dd> 
<dt><code>-track_names</code> <var>file</var></dt> 
<dd>File containing new names for output channels</dd> 
<dt><code>-diff</code></dt> 
<dd>Differentiate contour. This performs simple numerical differentiation on the contour by subtracting the amplitude of the current frame from the amplitude of the next. Although quick, this technique is crude and not recommended as the estimation of the derivate is done on only one point.</dd> 
<dt><code>-delta</code> <var>length</var></dt> 
<dd>Make delta coefficients (better form of differentiation). The argument to this option is the regression length of the delta calculation and can be between 2 and 4.</dd> 
<dt><code>-sm</code> <var>time</var></dt> 
<dd>Length of smoothing window in seconds. Various types of smoothing are available for tracks. This option specifies length of the smoothing window which affects the degree of smoothing, i.e. a longer value means more smoothing.</dd> 
<dt><code>-smtype</code> <var>median</var> | <var>mean</var></dt> 
<dd>Type of smoothing.</dd> 
<dt><code>-style</code> <var>style</var></dt> 
<dd>Convert track to another form. Currently only one form, &quot;label&quot;, is supported. This uses a specified cutoff to make a label file, with two labels, one for above the cutoff (see the <code>-pos</code> option), and one for below (see the <code>-neg</code> option).</dd> 
<dt><code>-t</code> <var>threshold</var></dt> 
<dd>Threshold for track to label conversion.</dd> 
<dt><code>-neg</code> <var>label</var></dt> 
<dd>Name of negative label in track to label conversion.</dd> 
<dt><code>-pos</code> <var>label</var></dt> 
<dd>Name of positive label in track to label conversion.</dd> 
<dt><code>-pc</code> <var>longest</var> | <var>first</var></dt> 
<dd>Combind given tracks in parallel. If option is &quot;longest&quot;, pad shorter tracks to longest, else if &quot;first&quot;, pad or cut them as appropriate to match the length of the first input track.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ch_lab(1) ch_utt(1)</p>
