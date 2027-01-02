---
title: "iksperf(1)"
name: "iksperf"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iksperf/"
description: "iksperf – measures the performance of the iksemel library"
---

<p>iksperf – measures the performance of the iksemel library</p>
 <h2>SYNOPSIS</h2>
<pre><code>iksperf [OPTIONS] FILE</code></pre><h2>DESCRIPTION</h2>
<p>Measures the performance of the iksemel library when parsing FILE.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Make all tests  </dd> 
<dt><b>-s</b>, <b>--sax</b></dt> 
<dd>Sax test  </dd> 
<dt><b>-d</b>, <b>--dom</b></dt> 
<dd>Tree generating test  </dd> 
<dt><b>-e</b>, <b>--serialize</b></dt> 
<dd>Tree serializing test  </dd> 
<dt><b>-1</b>, <b>--sha1</b></dt> 
<dd>SHA1 hashing test  </dd> 
<dt><b>-b</b>, <b>--block</b> <i>SIZE</i></dt> 
<dd>Parse the file in <i>SIZE</i> byte blocks  </dd> 
<dt><b>-m</b>, <b>--memdbg</b></dt> 
<dd>Trace malloc and free calls  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help text and exit  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ikslint</b>(1) <b>iksroster</b>(1)</p>
