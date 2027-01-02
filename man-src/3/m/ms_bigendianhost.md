---
title: "ms_bigendianhost(3)"
name: "ms_bigendianhost"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_bigendianhost/"
description: "ms_bigendianhost – Determine host computer byte order"
---

<p>ms_bigendianhost – Determine host computer byte order</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_bigendianhost ();</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_bigendianhost</b> is a run-time test of host computer byte order. It is assumed that there are only two possible byte orders: Most Significant Byte First (MSBF), i.e. big-endian, and Least Significant Byte First (LSBF), i.e. little-endian. No middle-endian schemes are accounted for.</p>
<p>Binary quantities in SEED are commonly big-endian, but it is not necessarily so.</p>
 <h2>RETURN VALUES</h2>
<p><b>ms_bigendianhost</b> returns 1 if the host is big-endian and 0 if the host is little-endian.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
