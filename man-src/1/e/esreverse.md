---
title: "esreverse(1)"
name: "esreverse"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esreverse/"
description: "esreverse – Report on the contents of an ES"
---

<p><code>esreverse</code> – Report on the contents of an ES</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>esreverse</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-host</code> <var>host</var>[:<var>port</var>]] [<code>-max</code> <var>max_frames</var> | <code>-m</code> <var>max_frames</var>] [<code>-freq</code> <var>frame_freq</var>] [<code>-tsout</code>] [<code>-pes</code> <code>-|-ts</code>] [<code>-server</code>] [<code>-x</code>] [<code>-h264</code> | <code>-avc</code> | <code>-h262</code>] <var>in_file</var> <var>out_file</var> | <code>-stdout</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Output a reversed stream derived from the input H.264 (MPEG-4/AVC) or H.262 (MPEG-2) elementary stream.</p>
<p>If output is to an H.222 Transport Stream, then fixed values for the PMT PID (0x66) and video PID (0x68) are used.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is the input elementary stream.</dd> 
<dt><var>out_file</var></dt> 
<dd>is the output stream, either an equivalent elementary stream, or an H.222 Transport Stream (but see Fl stdout No and Fl host below).</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output additional (debugging) messages</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-stdout</code></dt> 
<dd>Write output to &lt;stdout&gt;, instead of a named file. Forces <code>-quiet</code> and <code>-err stderr</code>.</dd> 
<dt><code>-host</code> <var>host</var>[:<var>port</var>]</dt> 
<dd>Writes output (over TCP/IP) to the named &lt;host&gt;, instead of to a named file. If &lt;port&gt; is not specified, it defaults to 88. Implies <code>-tsout</code>.</dd> 
<dt><code>-max</code> <var>max_frames</var> | <code>-m</code> <var>max_frames</var></dt> 
<dd>Maximum number of frames to read</dd> 
<dt><code>-freq</code> <var>frame_freq</var></dt> 
<dd>Specify the frequency of frames to try to keep when reversing. Defaults to 8.</dd> 
<dt><code>-tsout</code></dt> 
<dd>Output H.222 Transport Stream</dd> 
<dt><code>-pes</code>, <code>-ts</code></dt> 
<dd>The input file is TS or PS, to be read via the PES to ES reading mechanisms</dd> 
<dt><code>-server</code></dt> 
<dd>Also output as normal forward video as reversal data is being collected. Implies <code>-pes</code> and <code>-tsout</code>.</dd> 
<dt><code>-x</code></dt> 
<dd>Temporary extra debugging information</dd>
</dl> <h3>Stream type:</h3>
<p>If input is from a file, then the program will look at the start of the file to determine if the stream is H.264 or H.262 data. This process may occasionally come to the wrong conclusion, in which case the user can override the choice using the following switches.</p>
<dl> 
<dt><code>-h264</code>, <code>-avc</code></dt> 
<dd>Force the program to treat the input as MPEG-4/AVC.</dd> 
<dt><code>-h262</code></dt> 
<dd>Force the program to treat the input as MPEG-2.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
