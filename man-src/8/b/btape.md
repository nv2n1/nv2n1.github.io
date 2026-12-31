---
title: "btape(8)"
name: "btape"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btape/"
description: "btape – Bacula's Tape interface test program"
---

<p> btape – Bacula's Tape interface test program</p> <h2>SYNOPSIS</h2>
<pre><code>btape [options] device-name</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>btape</b> command.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show summary of options and commands.</dd> 
<dt><b>-b </b><i>bootstrap</i></dt> 
<dd>Specify a bootstrap file.</dd> 
<dt><b>-c </b><i>config</i></dt> 
<dd>Specify configuration file.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-p</b></dt> 
<dd>Proceed inspite of I/O errors.</dd> 
<dt><b>-s</b></dt> 
<dd>No signals (for debugging).</dd> 
<dt><b>-v</b></dt> 
<dd>Set verbose mode.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>autochanger</b></dt> 
<dd>test autochanger</dd> 
<dt><b>bsf</b></dt> 
<dd>backspace file</dd> 
<dt><b>bsr</b></dt> 
<dd>backspace record</dd> 
<dt><b>cap</b></dt> 
<dd>list device capabilities</dd> 
<dt><b>clear</b></dt> 
<dd>clear tape errors</dd> 
<dt><b>eod</b></dt> 
<dd>go to end of Bacula data for append</dd> 
<dt><b>eom</b></dt> 
<dd>go to the physical end of medium</dd> 
<dt><b>fill</b></dt> 
<dd>fill tape, write onto second volume</dd> 
<dt><b>unfill</b></dt> 
<dd>read filled tape</dd> 
<dt><b>fsf</b></dt> 
<dd>forward space a file</dd> 
<dt><b>fsr</b></dt> 
<dd>forward space a record</dd> 
<dt><b>help</b></dt> 
<dd>print this reference</dd> 
<dt><b>label</b></dt> 
<dd>write a Bacula label to the tape</dd> 
<dt><b>load</b></dt> 
<dd>load a tape</dd> 
<dt><b>quit</b></dt> 
<dd>quit btape</dd> 
<dt><b>rawfill</b></dt> 
<dd>use write() to fill tape</dd> 
<dt><b>readlabel</b></dt> 
<dd>read and print the Bacula tape label</dd> 
<dt><b>rectest</b></dt> 
<dd>test record handling functions</dd> 
<dt><b>rewind</b></dt> 
<dd>rewind the tape</dd> 
<dt><b>scan</b></dt> 
<dd>read() tape block by block to EOT and report</dd> 
<dt><b>scanblocks</b></dt> 
<dd>Bacula read block by block to EOT and report</dd> 
<dt><b>status</b></dt> 
<dd>print tape status</dd> 
<dt><b>test</b></dt> 
<dd>General test Bacula tape functions</dd> 
<dt><b>weof</b></dt> 
<dd>write an EOF on the tape</dd> 
<dt><b>wr</b></dt> 
<dd>write a single Bacula block</dd> 
<dt><b>rr</b></dt> 
<dd>read a single record</dd> 
<dt><b>rb</b></dt> 
<dd>read a single bacula block</dd> 
<dt><b>qfill</b></dt> 
<dd>quick fill command</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bscan</b>(1), <b>bextract</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>
