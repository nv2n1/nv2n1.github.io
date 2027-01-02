---
title: "uprecords(1)"
name: "uprecords"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uprecords/"
description: "uprecords – provides uptime records"
---

<p>uprecords – provides uptime records</p>
 <h2>SYNOPSIS</h2>
<pre><code>uprecords [ -?abBcfkKMsv ] [ -i &lt;interval&gt; ] [ -m &lt;count&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>uprecords</b> program.</p>
<p><b>uprecords</b> is a program that provides record statistics from the <b>uptimed(8)</b> program.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b></dt> 
<dd>Show usage</dd> 
<dt><b>-a</b></dt> 
<dd>Do not print ANSI codes</dd> 
<dt><b>-b -B</b></dt> 
<dd>Sort by time of bootup, oldest entry first. -B reverses. Option implies -s. Do not print ANSI codes</dd> 
<dt><b>-c</b></dt> 
<dd>Do not show current entry if not in top entries</dd> 
<dt><b>-f</b></dt> 
<dd>Run continuously in a loop</dd> 
<dt><b>-k -K</b></dt> 
<dd>Sort by kernel/system name. -K reverses. Option implies -s.</dd> 
<dt><b>-M</b></dt> 
<dd>Show next milestone</dd> 
<dt><b>-s</b></dt> 
<dd>Do not print extra statistics</dd> 
<dt><b>-i</b> &lt;interval&gt;</dt> 
<dd>Use &lt;interval&gt; seconds for loop instead of 5, implies -f</dd> 
<dt><b>-m</b> &lt;count&gt;</dt> 
<dd>Show a maximum of top COUNT entries instead of 10</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uptimed</b>(8)</p>
 <h2>AUTHOR</h2>
<p>Rob Kaper &lt;cap@capsi.com&gt;.</p>
<p>This manual page was written by Alan Ford &lt;alan@whirlnet.co.uk&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>uptimed</b> version 0.3.7.</p>
