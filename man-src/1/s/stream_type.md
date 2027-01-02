---
title: "stream_type(1)"
name: "stream_type"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stream_type/"
description: "stream-type – Guess the type of a stream file"
---

<p><code>stream-type</code> – Guess the type of a stream file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>stream-type</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] <var>in_file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Attempt to determine if an input stream is Transport Stream, Program Stream, or Elementary Stream, and if the latter, if it is H.262 or H.264 (i.e., MPEG-2 or MPEG-4/AVC respectively). The mechanisms used are fairly crude, assuming that:</p>
<ul> <li>data is byte aligned</li> <li>for TS, the first byte in the file will be the start of a NAL unit, and PAT/PMT packets will be findable</li> <li>for PS, the first packet starts immediately at the start of the file, and is a pack header</li> <li>if the first 1000 packets could be H.262 *or* H.264, then the data is assumed to be H.264 (the program doesn't try to determine sensible sequences of H.262/H.264 packets, so this is a reasonable way of guessing)</li>
</ul><p>It is quite possible that data which is not relevant will be misidentified</p><h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is the file to analyse</dd>
</dl> <h3>Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output more detailed information about how it is making its decision</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The program exit value is:</p>
<dl> 
<dt>10</dt> 
<dd>if it detects Transport Stream,</dd> 
<dt>11</dt> 
<dd>if it detects Program Stream,</dd> 
<dt>12</dt> 
<dd>if it detects Elementary Stream containing H.262 (MPEG-2),</dd> 
<dt>14</dt> 
<dd>if it detects Elementary Stream containing H.264 (MPEG-4/AVC),</dd> 
<dt>5</dt> 
<dd>if it looks like it might be PES,</dd> 
<dt>9</dt> 
<dd>if it really cannot decide, or</dd> 
<dt>0</dt> 
<dd>if some error occurred</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
