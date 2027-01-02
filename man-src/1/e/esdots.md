---
title: "esdots(1)"
name: "esdots"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esdots/"
description: "esdots – Present the content of an ES as a sequence of characters"
---

<p><code>esdots</code> – Present the content of an ES as a sequence of characters</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>esdots</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-max</code> <var>max_units</var> | <code>-m</code> <var>max_units</var>] [<code>-pes</code> | <code>-ts</code>] [<code>-hasheos</code>] [<code>-es</code>] [<code>-gop</code>] [<code>-fr</code> <var>frame_rate</var>] <var>in_file</var> | <code>-stdin</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Present the content of an H.264 (MPEG-4/AVC), H.262 (MPEG-2) or AVS elementary stream as a sequence of characters, representing access units/MPEG-2 items/AVS items.</p>
<p>(Note that for H.264 it is access units and not frames that are represented, and for H.262 it is items and not pictures.)</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is an H.222 Transport Stream file (but see <code>-stdin</code>)</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information about packets</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-max</code> <var>max_units</var>, <code>-m</code> <var>max_units</var></dt> 
<dd>Maximum number of entities to read</dd> 
<dt><code>-pes</code>, <code>-ts</code></dt> 
<dd>The input file is TS or PS, to be read via the PES-&gt;ES reading mechanisms</dd> 
<dt><code>-hasheos</code></dt> 
<dd>Print a # on finding an EOS (end-of-stream) NAL unit rather than stopping (only applies to H.264)</dd> 
<dt><code>-es</code></dt> 
<dd>Report ES units, rather than any 'higher' unit (not necessarily supported for all file types)</dd> 
<dt><code>-gop</code></dt> 
<dd>Show the duration of each GOP (for MPEG-2 steams) OR the distance between random access points (H.264)</dd> 
<dt><code>-fr</code></dt> 
<dd>Set the video frame rate (default = 25 fps)</dd>
</dl> <h3>Stream type:</h3>
<p>If input is from a file, then the program will look at the start of the file to determine if the stream is H.264 or H.262 data. This process may occasionally come to the wrong conclusion, in which case the user can override the choice using the following switches.</p>
<p>For AVS data, the program will never guess correctly, so the user must specify the file type, using -avs.</p>
<p>If input is from standard input (via -stdin), then it is not possible for the program to make its own decision on the input stream type. Instead, it defaults to H.262, and relies on the user indicating if this is wrong.</p>
<dl> 
<dt><code>-h264</code>, <code>-avc</code></dt> 
<dd>Force the program to treat the input as MPEG-4/AVC.</dd> 
<dt><code>-h262</code></dt> 
<dd>Force the program to treat the input as MPEG-2.</dd> 
<dt><code>-avs</code></dt> 
<dd>Force the program to treat the input as AVS.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
