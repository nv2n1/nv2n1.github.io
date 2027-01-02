---
title: "es2ts(1)"
name: "es2ts"
section: "1"
letter: "e"
url: "/docs/linux/man/1-es2ts/"
description: "es2ts – Convert an ES video stream to H.222 TS"
---

<p><code>es2ts</code> – Convert an ES video stream to H.222 TS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>es2ts</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-pid</code> <var>pid_no</var>] [<code>-pmt</code> <var>pmt_pid_no</var>] [<code>-host</code> <var>host</var>[:<var>port</var>]] [<code>-max</code> <var>max_units</var> | <code>-m</code> <var>max_units</var>] <var>in_file</var> | <code>-stdin</code> <var>out_file</var> | [<code>-stdout</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Convert an elementary video stream to H.222 transport stream. Supports input streams conforming to MPEG-2 (H.262), MPEG-4/AVC (H.264) and AVS. Also supports MPEG-1 input streams, insofar as MPEG-2 is backwards compatible with MPEG-1.</p>
<p>Note that this program works by reading and packaging the elementary stream packages directly - it does not parse them as H.262 or H.264 data.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is a file containing the Elementary Stream data (but see -stdin below)</dd> 
<dt><var>out_file</var></dt> 
<dd>is an H.222 Transport Stream file (but see -stdout and -host below)</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output summary information about each ES packet as it is read</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-pid</code> <var>pid_no</var></dt> 
<dd><var>pid_no</var> is the video PID to use for the data. Use '-pid 0x&lt;pid&gt;' to specify a hex value. [default = 0x68]</dd> 
<dt><code>-pmt</code> <var>pmt_pid_no</var></dt> 
<dd><var>pmt_pid_no</var> is the PMT PID to use. Use '-pmt 0x&lt;pid&gt;' to specify a hex value. [default = 0x66]</dd> 
<dt><code>-max</code> <var>max_units</var>, <code>-m</code> <var>max_units</var></dt> 
<dd>Maximum number of ES data units to read</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><code>-stdout</code></dt> 
<dd>Write output to &lt;stdout&gt;, instead of a named file Forces -quiet and -err stderr.</dd> 
<dt><code>-host</code> <var>host</var>[:<var>port</var>]</dt> 
<dd>Writes output (over TCP/IP) to the named <var>host</var>, instead of to a named file. If <var>port</var> is not specified, it defaults to 88.</dd>
</dl> <h3>Stream type</h3>
<p>When the TS data is being output, it is flagged to indicate whether it conforms to H.262, H.264 or AVS. It is important to get this right, as it will affect interpretation of the TS data.</p>
<p>If input is from a file, then the program will look at the start of the file to determine if the stream is H.264, H.262 or AVS. This process may occasionally come to the wrong conclusion, in which case the user can override the choice using the following switches.</p>
<p>If input is from standard input (via -stdin), then it is not possible for the program to make its own decision on the input stream type. Instead, it defaults to H.262, and relies on the user indicating if this is wrong.</p>
<dl> 
<dt><code>-h264</code>, <code>-avc</code></dt> 
<dd>Force the program to treat the input as MPEG-4/AVC.</dd> 
<dt><code>-h262</code></dt> 
<dd>Force the program to treat the input as MPEG-2.</dd> 
<dt><code>-avs</code></dt> 
<dd>Force the program to treat the input as AVS.</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p> <h2>BUGS</h2>
<p>For the moment, the video input must be H.264 or AVS, and the audio input ADTS, AC-3 ATSC or MPEG layer 2. Also, the audio is assumed to have a constant number of samples per frame.</p>
