---
title: "ms_gswap2a(3)"
name: "ms_gswap2a"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_gswap2a/"
description: "ms_gswap – Generalized, in-place byte swapping routines"
---

<p>ms_gswap – Generalized, in-place byte swapping routines</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
void  ms_gswap2 ( void *data2 );
void  ms_gswap3 ( void *data3 );
void  ms_gswap4 ( void *data4 );
void  ms_gswap8 ( void *data8 );
void  ms_gswap2a ( void *data2 );
void  ms_gswap4a ( void *data4 );
void  ms_gswap8a ( void *data8 );</code></pre><h2>DESCRIPTION</h2>
<p>These routines swap between LSBF (little-endian) and MSBF (big-endian) byte orders. The specified quantities are swapped in-place.</p>
<p>The <b>ms_gswap*a</b> routines are provided for backwards compatibility, but should not be used in new code. They are aliases for the regular versions above.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>
