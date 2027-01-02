---
title: "esreport(1)"
name: "esreport"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esreport/"
description: "esreport – Report on the contents of an ES"
---

<p><code>esreport</code> – Report on the contents of an ES</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>esmerge</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-frames</code> | <code>-findfields</code> | <code>-afd</code> | <code>-es</code>] [<code>-framesize</code>] [<code>-frametype</code>] [<code>-x</code>] [<code>-max</code> <var>max-units</var> | <code>-m</code> <var>max_units</var>] [<code>-pes</code> | <code>-ts</code>] [<code>-pesreport</code>] [<code>-h264</code> | <code>-avc</code> | <code>-h262</code> | <code>-avs</code>] <var>in_file</var> | <code>-stdin</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Report on the content of an elementary stream containing H.264 (MPEG-4/AVC), H.262 (MPEG-2) or AVS video data.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is the Elementary Stream file (but see -stdin below)</dd>
</dl> <h3>What to report</h3>
<p>The default is to report on H.262 items, AVS frames or H.264 NAL units. Other choices are:</p>
<dl> 
<dt><code>-frames</code></dt> 
<dd>Report by frames. The default for AVS.</dd> 
<dt><code>-findfields</code></dt> 
<dd>Report on any fields in the data. Ignored for AVS.</dd> 
<dt><code>-afd</code></dt> 
<dd>Report (just) on AFD changes in H.262. Ignored for the other types of file.</dd> 
<dt><code>-es</code></dt> 
<dd>Report on ES units.</dd>
</dl>
<p>Reporting on frames may be modified by:</p>
<dl> 
<dt><code>-framesize</code></dt> 
<dd>Report on the sizes of frames (mean, etc.).</dd> 
<dt><code>-frametype</code></dt> 
<dd>Report on the numbers of different type of frame.</dd>
</dl>
<p>(in fact, both of these imply -frame).</p> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>For H.262 data, output information about the data in each MPEG-2 item. For ES units, output information about the data in each ES unit. Ignored for H.264 data.</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output summary information (i.e., the number of entities in the file, statistics, etc.)</dd> 
<dt><code>-x</code></dt> 
<dd>Show details of each NAL unit as it is read.</dd> 
<dt><code>-stdin</code></dt> 
<dd>Take input from &lt;stdin&gt;, instead of a named file</dd> 
<dt><code>-max</code> <var>max_units</var>, <code>-m</code> <var>max_units</var></dt> 
<dd>Maximum number of NAL units/MPEG-2 items/AVS frames/ES units to read. If -frames, then the program will stop after that many frames. If reading 'frames', MPEG-2 and AVS will also count sequence headers and sequence end.</dd> 
<dt><code>-pes</code>, <code>-ts</code></dt> 
<dd>The input file is TS or PS, to be read via the PES to ES reading mechanisms</dd> 
<dt><code>-pesreport</code></dt> 
<dd>Report on PES headers. Implies <code>-pes</code> and <code>-q</code>.</dd>
</dl> <h3>Stream type:</h3>
<p>If input is from a file, then the program will look at the start of the file to determine if the stream is H.264, H.262 or AVS data. This process may occasionally come to the wrong conclusion, in which case the user can override the choice using the following switches.</p>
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
