---
title: "pprof2calltree(1)"
name: "pprof2calltree"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pprof2calltree/"
description: "pprof2calltree – convert APD profiling data to KCachegrind calltree format"
---

<p>pprof2calltree – convert APD profiling data to KCachegrind calltree format</p> <h2>SYNOPSIS</h2>
<pre><code>pprof2calltree -f input</code></pre><h2>DESCRIPTION</h2>
<p><b>pprof2calltree</b> reads the pprof profiling data output by APD (http://pecl.php.net/apd/), and converts it into calltree format for use by KCachegrind.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>input</i></dt> 
<dd>Specifies the APD pprof trace file to convert. This generally has a name of the form <i>pprof.XXXXX.Y</i>. The calltree output for KCachegrind will then be written to the file <i>cachegrind.out.XXXXX.Y</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Suppose you profile a script with APD and obtain the pprof trace file <i>pprof.12345.1</i>. You can then work with this data in KCachegrind as follows.</p>

<p>pprof2calltree -f pprof.12345.1
<br/>
kcachegrind cachegrind.out.12345.1</p> <h2>SEE ALSO</h2>
<p><b>kcachegrind</b>(1).</p> <h2>AUTHOR</h2>
<p>This converter was written by George Schlossnagle &lt;george@omniti.com&gt;. <br/> This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
