---
title: "dprof2calltree(1)"
name: "dprof2calltree"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dprof2calltree/"
description: "dprof2calltree – convert perl's DProf profiling data to KCachegrind calltree format"
---

<p>dprof2calltree – convert perl's DProf profiling data to KCachegrind calltree format</p> <h2>SYNOPSIS</h2>
<pre><code>dprof2calltree -f input [ -o output ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dprof2calltree</b> reads the <i>tmon.out</i> profiling data output by Perl's Devel::DProf profiling package, and converts it into calltree format for use by KCachegrind.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>input</i></dt> 
<dd>Specifies the DProf <i>tmon.out</i> file to convert.</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>Write the calltree output to the given file for use by KCachegrind. If omitted, the output will be written to file of the form <i>cachgrind.out.&lt;input&gt;</i>.</dd>
</dl> <h2>EXAMPLE</h2>
<p>If you run a perl script as:</p>

<p>perl -d:DProf yourscript.pl</p>
<p>then this will write profiling data to <i>tmon.out</i>. You can then work with this data in KCachegrind as follows:</p>

<p>dprof2calltree -f tmin.out -o cachegrind.out.foo
<br/>
kcachegrind cachegrind.out.foo</p> <h2>SEE ALSO</h2>
<p><b>kcachegrind</b>(1).</p> <h2>AUTHOR</h2>
<p>This converter was written by George Schlossnagle &lt;george@omniti.com&gt;. <br/> This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
