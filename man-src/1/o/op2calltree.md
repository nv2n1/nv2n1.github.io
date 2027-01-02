---
title: "op2calltree(1)"
name: "op2calltree"
section: "1"
letter: "o"
url: "/docs/linux/man/1-op2calltree/"
description: "op2calltree – convert OProfile profiling data to KCachegrind calltree format"
---

<p>op2calltree – convert OProfile profiling data to KCachegrind calltree format</p> <h2>SYNOPSIS</h2>
<pre><code>op2calltree</code></pre><h2>DESCRIPTION</h2>
<p><b>op2calltree</b> reads the profiling data output by OProfile v0.8 and converts it into calltree format for use by KCachegrind.</p>
<p>The OProfile data must be supplied on standard input, and should be obtained by running:</p>

<p>opreport -gdf</p>
<p>This converter will then write a separate calltree data file for each application, to a file of the form <i>oprof.out.&lt;app&gt;</i>.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>SEE ALSO</h2>
<p><b>kcachegrind</b>(1).</p> <h2>AUTHOR</h2>
<p>This converter was written by Josef Weidendorfer &lt;Josef.Weidendorfer@gmx.de&gt;. <br/> This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
