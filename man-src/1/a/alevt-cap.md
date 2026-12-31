---

title: "alevt-cap(1)"
name: "alevt-cap"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alevt-cap/"
description: "alevt-cap – capture teletext windows."
---

<p>alevt-cap – capture teletext windows.</p> <h2>SYNOPSIS</h2>
<pre><code>alevt-cap [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>alevt-cap</b> commands.</p>
<p><b>alevt-cap</b> is a program to capture teletext pages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cs -charset &lt;latin-1/2/koi8-r/iso-8859-7&gt;</b></dt> 
<dd>character set</dd> 
<dt><b>-f -format &lt;fmt[,options]&gt;</b></dt> 
<dd>format to save</dd> 
<dt><b>-f help -format help</b></dt> 
<dd>lists available storage formats</dd> 
<dt><b>-h -help</b></dt> 
<dd>print this page</dd> 
<dt><b>-n -name &lt;filename&gt;</b></dt> 
<dd>page name to save <b>-t -timeout &lt;secs&gt;</b> timeout</dd> 
<dt><b>-s -sid &lt;sid&gt;</b></dt> 
<dd>service pid</dd> 
<dt><b>-t -ttpid &lt;ttpid&gt;</b></dt> 
<dd>teletext pid</dd> 
<dt><b>-v -vbi &lt;vbidev&gt;</b></dt> 
<dd>vbi device</dd> 
<dt>Sequence: /dev/vbi; /dev/vbi0; /dev/video0; /dev/dvb/adapter0/demux0</dt> 
 
<dt>ppp.ss stands for a page number and an optional</dt> 
<dd>subpage number (example: 123.4).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-alevt-date/">alevt-date</a></b>(1)<b>,</b>alevt<b>(1).</b></p> <h2>AUTHOR</h2>
<p>alevt-cap was written by Edgar Toernig &lt;froese@gmx.de&gt;.</p>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
