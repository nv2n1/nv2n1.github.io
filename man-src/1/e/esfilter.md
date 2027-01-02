---
title: "esfilter(1)"
name: "esfilter"
section: "1"
letter: "e"
url: "/docs/linux/man/1-esfilter/"
description: "esfilter – Output a filtered or truncated version of an elementary stream"
---

<p><code>esfilter</code> – Output a filtered or truncated version of an elementary stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>esfilter</code></td> <td><code>-copy</code> | <code>-filter</code> | <code>-strip</code> [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-host</code> <var>dest_ip</var>[:<var>port</var>]] [<code>-max</code> <var>max_frames</var> | <code>-m</code> <var>max_frames</var>] [<code>-freq</code> <var>keep_frequency</var>] [<code>-allref</code>] [<code>-tsout</code>] [<code>-pes</code> | <code>-ts</code>] [<code>-h264</code> | <code>-avc</code> | <code>-h262</code>] <var>in_file</var> | <code>-stdin</code> <var>out_file</var> | <code>-stdout</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Output a filtered or truncated version of an elementary stream. The input is either H.264 (MPEG-4/AVC) or H.262 (MPEG-2). The output is either an elementary stream, or an H.222 transport stream</p>
<p>If output is to an H.222 Transport Stream, then fixed values for the PMT PID (0x66) and video PID (0x68) are used.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is the input elementary stream (but see <code>-stdin</code> below).</dd> 
<dt><var>out_file</var></dt> 
<dd>is the output stream, either an equivalent elementary stream, or an H.222 Transport Stream (but see <code>-stdout</code> and <code>-host</code> below).</dd>
</dl> <h3>Actions</h3>
<dl> 
<dt><code>-copy</code></dt> 
<dd>Copy the input data to the output file (mostly useful as a way of truncating data with <code>-max</code>)</dd> 
<dt><code>-filter</code></dt> 
<dd>Filter data from input to output, aiming to keep every <var>keep_frequency</var>th frame (where <var>keep_frequency</var> is specified by <code>-freq</code>).</dd> 
<dt><code>-strip</code></dt> 
<dd>For H.264, output just the IDR and I pictures, for H.262, output just the I pictures, but see <code>-allref</code> below.</dd>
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
<dt><code>-host</code> <var>dest_ip</var>[:<var>port</var>]</dt> 
<dd>Writes output (over TCP/IP) to the named <var>host</var>, instead of to a named file. If <var>port</var> is not specified, it defaults to 88. Implies <code>-tsout</code>.</dd> 
<dt><code>-max</code> <var>max_frames</var>, <code>-m</code> <var>max_frames</var></dt> 
<dd>Maximum number of frames to read (for <code>-filter</code> and <code>-strip</code>), or ES units/NAL units (for <code>-copy</code>).</dd> 
<dt><code>-freq</code> <var>keep_frequency</var></dt> 
<dd>Specify the frequency of frames to try to keep with -filter. Defaults to 8.</dd> 
<dt><code>-allref</code></dt> 
<dd>With <code>-strip</code>, keep all reference pictures (H.264) or all I and P pictures (H.262)</dd> 
<dt><code>-tsout</code></dt> 
<dd>Output data as Transport Stream PES packets (the default is as Elementary Stream)</dd> 
<dt><code>-pes</code>, <code>-ts</code></dt> 
<dd>The input file is TS or PS, to be read via the PES-&gt;ES reading mechanisms. Not allowed with <code>-stdin</code>.</dd>
</dl> <h3>Stream type:</h3>
<p>If input is from a file, then the program will look at the start of the file to determine if the stream is H.264 or H.262 data. This process may occasionally come to the wrong conclusion, in which case the user can override the choice using the following switches.</p>
<p>If input is from standard input (via -stdin), then it is not possible for the program to make its own decision on the input stream type. Instead, it defaults to H.262, and relies on the user indicating if this is wrong.</p>
<dl> 
<dt><code>-h264</code>, <code>-avc</code></dt> 
<dd>Force the program to treat the input as MPEG-4/AVC.</dd> 
<dt><code>-h262</code></dt> 
<dd>Force the program to treat the input as MPEG-2.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
