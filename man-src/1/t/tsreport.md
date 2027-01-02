---
title: "tsreport(1)"
name: "tsreport"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsreport/"
description: "tsreport – get info about the streams within a transport stream."
---

<p><code>tsreport</code> – get info about the streams within a transport stream.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsinfo</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-timing</code> | <code>-t</code>] [<code>-max</code> <var>max_read</var> | <code>-m</code> <var>max_read</var>] [<code>-data</code>] <var>file</var> | <code>-stdin</code></td> </tr>
</table><table> <tr> <td><code>tsinfo</code></td> <td><code>-buffering</code> | <code>-b</code> [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-max</code> <var>max_read</var> | <code>-m</code> <var>max_read</var>] [<code>-o</code> <var>csv_file</var> [<code>-32</code>]] [<code>-cnt</code>] [<code>-prog</code> <var>prog_no</var>] [<code>-tfmt</code> <var>time_format</var>] [<code>-tafmt</code> <var>time_format</var>] <var>file</var> | <code>-stdin</code></td> </tr>
</table><table> <tr> <td><code>tsinfo</code></td> <td><code>-justpid</code> <var>pid</var> [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-max</code> <var>max_read</var> | <code>-m</code> <var>max_read</var>] <var>file</var> | <code>-stdin</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Report on the streams in a Transport Stream. In general the most useful inforation is returned by the <code>-b</code> option.</p> <h3>Common options</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information about packets</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Output less information</dd> 
<dt><code>-m</code> <var>max_scan</var>, <code>-max</code> <var>max_scan</var></dt> 
<dd><var>max_scan</var> is the Number of TS packets to scan. Defaults to the entire file.</dd> 
<dt><code>-stdin</code></dt> 
<dd>Input from standard input, instead of a file</dd> 
<dt><var>file</var></dt> 
<dd>The transport stream file to get info on. If <code>-stdin</code> is specified then no <var>file</var> is expected</dd>
</dl> <h3><code>-b</code>, <code>-buffering</code></h3>
<p>Report on the differences between PCR and PTS, and between PCR and DTS. This is relevant to the size of buffers needed in the decoder. Also reports bitrates; the max bitrate is calculated over 0.5sec</p>
<dl> 
<dt><code>-o</code> <var>csv_file</var> [<code>-32</code>]</dt> 
<dd>Output timing in to a CSV file called <var>csv_file</var>. If <code>-32</code> is used as well then the timing ifo is restricted to the bottom 32 bits</dd> 
<dt><code>-cnt</code> <var>pid</var></dt> 
<dd>Check values of continuity_counter for pid <var>pid</var>. Writes all the values of the counter to a file called continuity_counter.txt.</dd> 
<dt><code>-prog</code> <var>prog_no</var></dt> 
<dd>Report on program prog_no [default = 1] (hopefully default will be 'all' in the future)</dd> 
<dt><code>-tfmt</code> <var>time_format</var></dt> 
<dd>Specify format of time differences.</dd> 
<dt><code>-tafmt</code> <var>time_format</var></dt> 
<dd>Specify format of absolute times. <p><var>time_format</var> is one of</p> <dl> 
<dt><code>90</code></dt> 
<dd>[Default] show as 90KHz timestamps (suffix 't' on the values: e.g., 4362599t).</dd> 
<dt><code>27</code></dt> 
<dd>Show as 27MHz timestamps (similar, e.g., 25151:000t).</dd> 
<dt><code>32</code></dt> 
<dd>Show as 90KHz timestamps, but only the low 32 bits.</dd> 
<dt><code>ms</code></dt> 
<dd>Show as milliseconds.</dd> 
<dt><code>hms</code></dt> 
<dd>Show as hours/minutes/seconds (H:MM:SS.ssss, the H can be more than one digit if necessary)</dd> </dl> </dd>
</dl> <h3><code>-justpid</code> <var>pid</var></h3>
<p>Just show data (file offset, index, adaptation field and payload) for TS packets with the given PID. PID 0 is allowed (i.e., the PAT)</p> <h2>SEE ALSO</h2>
<p>tsinfo(1), pcapreport(1)</p>
