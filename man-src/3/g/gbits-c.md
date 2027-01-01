---
title: "gbits.c(3)"
name: "gbits-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbits-c/"
description: "gbits.c – Functions to pack and unpack bits to/from a packed bit string."
---

<p>gbits.c – Functions to pack and unpack bits to/from a packed bit string.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>void g2c_gbit_int (unsigned char *in, int *iout, int iskip, int nbits) Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. int g2c_gbits_int (unsigned char *in, int *iout, int iskip, int nbits, int nskip, int n) Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. void gbit (unsigned char *in, g2int *iout, g2int iskip, g2int nbits) Get arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. void gbits (unsigned char *in, g2int *iout, g2int iskip, g2int nbits, g2int nskip, g2int n) Unpack arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. void sbit (unsigned char *out, g2int *in, g2int iskip, g2int nbits) Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array. void sbits (unsigned char *out, g2int *in, g2int iskip, g2int nbits, g2int nskip, g2int n) Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array.</p><h2>Detailed Description</h2>
<p>Functions to pack and unpack bits to/from a packed bit string.</p>

<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition in file <b>gbits.c</b>.</p> <h2>Function Documentation</h2> <h3>void g2c_gbit_int (unsigned char * in, int * iout, int iskip, int nbits)</h3>
<p>Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. This is similar to <b>gbit()</b>, but with int types instead of <b>g2int</b>.</p>

<p><b>Parameters</b></p>
<p><i>in</i> pointer to character array input.
<br/>
<i>iout</i> pointer that gets the unpacked array output.
<br/>
<i>iskip</i> initial number of bits to skip.
<br/>
<i>nbits</i> number of bits to take.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>113</b> of file <b>gbits.c</b>.</p>
<p>References <b>g2c_gbits_int()</b>.</p> <h3>int g2c_gbits_int (unsigned char * in, int * iout, int iskip, int nbits, int nskip, int n)</h3>
<p>Extract arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array. This is similar to <b>gbits()</b>, but with int types instead of <b>g2int</b>.</p>

<p><b>Parameters</b></p>
<p><i>in</i> Pointer to character array input.
<br/>
<i>iout</i> Pointer that gets the unpacked array output.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to take.
<br/>
<i>nskip</i> Additional number of bits to skip on each iteration.
<br/>
<i>n</i> Number of iterations.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/31/22</p>
<p>Definition at line <b>137</b> of file <b>gbits.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_NOERROR</b>, and <b>gbits()</b>.</p>
<p>Referenced by <b>g2c_gbit_int()</b>.</p> <h3>void gbit (unsigned char * in, <b>g2int</b> * iout, <b>g2int</b> iskip, <b>g2int</b> nbits)</h3>
<p>Get arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array.</p>
<p><b>Parameters</b></p>
<p><i>in</i> pointer to character array input.
<br/>
<i>iout</i> pointer that gets the unpacked array output.
<br/>
<i>iskip</i> initial number of bits to skip.
<br/>
<i>nbits</i> number of bits to take.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>20</b> of file <b>gbits.c</b>.</p>
<p>References <b>gbits()</b>.</p>
<p>Referenced by <b>comunpack()</b>, <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, <b>g2_getfld()</b>, <b>g2_gribend()</b>, <b>g2_info()</b>, <b>g2_unpack1()</b>, <b>g2_unpack2()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack5()</b>, <b>g2_unpack6()</b>, <b>g2c_check_msg()</b>, <b>g2c_unpack7_int()</b>, and <b>seekgb()</b>.</p> <h3>void gbits (unsigned char * in, <b>g2int</b> * iout, <b>g2int</b> iskip, <b>g2int</b> nbits, <b>g2int</b> nskip, <b>g2int</b> n)</h3>
<p>Unpack arbitrary size values from a packed bit string, right justifying each value in the unpacked iout array.</p>
<p><b>Parameters</b></p>
<p><i>in</i> Pointer to character array input.
<br/>
<i>iout</i> Pointer that gets the unpacked array output.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to take.
<br/>
<i>nskip</i> Additional number of bits to skip on each iteration.
<br/>
<i>n</i> Number of iterations.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>57</b> of file <b>gbits.c</b>.</p>
<p>Referenced by <b>aecunpack_int()</b>, <b>comunpack()</b>, <b>g2_unpack3()</b>, <b>g2_unpack4()</b>, <b>g2_unpack6()</b>, <b>g2c_gbits_int()</b>, <b>gbit()</b>, <b>pngunpack_int()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p> <h3>void sbit (unsigned char * out, <b>g2int</b> * in, <b>g2int</b> iskip, <b>g2int</b> nbits)</h3>
<p>Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array.</p>
<p><b>Parameters</b></p>
<p><i>out</i> Pointer to packed array output. Must be allocated large enough to hold output.
<br/>
<i>in</i> Pointer that gets the unpacked array input.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to pack.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>38</b> of file <b>gbits.c</b>.</p>
<p>References <b>sbits()</b>.</p>
<p>Referenced by <b>compack()</b>, <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, <b>g2_create()</b>, <b>g2_gribend()</b>, <b>misspack()</b>, and <b>simpack()</b>.</p> <h3>void sbits (unsigned char * out, <b>g2int</b> * in, <b>g2int</b> iskip, <b>g2int</b> nbits, <b>g2int</b> nskip, <b>g2int</b> n)</h3>
<p>Store arbitrary size values into a packed bit string, taking the low order bits from each value in the unpacked array.</p>
<p><b>Parameters</b></p>
<p><i>out</i> Pointer to packed array output. Must be allocated large enough to hold output.
<br/>
<i>in</i> Pointer that gets the unpacked array input.
<br/>
<i>iskip</i> Initial number of bits to skip.
<br/>
<i>nbits</i> Number of bits to pack.
<br/>
<i>nskip</i> Additional number of bits to skip on each iteration.
<br/>
<i>n</i> Number of iterations.</p>
<p><b>Author</b></p>
<p>NOAA Programmer</p>
<p>Definition at line <b>178</b> of file <b>gbits.c</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, <b>compack()</b>, <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>jpcpack_int()</b>, <b>misspack()</b>, <b>pngpack_int()</b>, <b>sbit()</b>, and <b>simpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
