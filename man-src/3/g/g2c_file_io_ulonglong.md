---
title: "g2c_file_io_ulonglong(3)"
name: "g2c_file_io_ulonglong"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_file_io_ulonglong/"
description: "g2cio.c – File I/O functions for the g2c library."
---

<p>g2cio.c – File I/O functions for the g2c library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Macros</h3><pre><code>#define BITSHIFT_15 15
15 bits. #define BITSHIFT_31 31
31 bits. #define BITSHIFT_63 63
63 bits. #define BITSHIFT_7 7
7 bits.</code></pre><h3>Functions</h3><p>int g2c_file_io (FILE *f, int write, int g2ctype, void *var) Read or write a big-endian integer type to an open file, with conversion between native and big-endian format. int g2c_file_io_byte (FILE *f, int write, char *var) Read or write a big-endian signed byte to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_int (FILE *f, int write, int *var) Read or write a big-endian 4-byte signed int to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_longlong (FILE *f, int write, long long *var) Read or write a big-endian signed long long to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_short (FILE *f, int write, short *var) Read or write a big-endian signed short to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers. int g2c_file_io_template (FILE *f, int rw_flag, int map, long long int *template_value) Read or write a big-endian 4-byte int or unsigned int from or to an open file, with conversion between native and big-endian format, and handling of GRIB negative numbers. int g2c_file_io_ubyte (FILE *f, int write, unsigned char *var) Read or write a big-endian unsigned byte to an open GRIB2 file, with conversion between native and big-endian format. int g2c_file_io_uint (FILE *f, int write, unsigned int *var) Read or write a big-endian 4-byte unsigned int to an open GRIB2 file, with conversion between native and big-endian format. int g2c_file_io_ulonglong (FILE *f, int write, unsigned long long *var) Read or write a big-endian unsigned long long to an open GRIB2 file, with conversion between native and big-endian format. int g2c_file_io_ushort (FILE *f, int write, unsigned short *var) Read or write a big-endian unsigned short to an open GRIB2 file, with conversion between native and big-endian format.</p><h2>Detailed Description</h2>
<p>File I/O functions for the g2c library.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Nov 11, 2022</p>
<p>Definition in file <b>g2cio.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define BITSHIFT_15 15</h3>
<p>15 bits.</p>
<p>Definition at line <b>10</b> of file <b>g2cio.c</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>.</p> <h3>#define BITSHIFT_31 31</h3>
<p>31 bits.</p>
<p>Definition at line <b>11</b> of file <b>g2cio.c</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>.</p> <h3>#define BITSHIFT_63 63</h3>
<p>63 bits.</p>
<p>Definition at line <b>12</b> of file <b>g2cio.c</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>.</p> <h3>#define BITSHIFT_7 7</h3>
<p>7 bits.</p>
<p>Definition at line <b>9</b> of file <b>g2cio.c</b>.</p>
<p>Referenced by <b>g2c_file_io()</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_file_io (FILE * f, int write, int g2ctype, void * var)</h3>
<p>Read or write a big-endian integer type to an open file, with conversion between native and big-endian format. GRIB2 handles negative numbers in a special way. Instead of storing two-compliments, like every other programmer and computing organization in the world, GRIB2 flips the first bit, then stores the rest of the int as an unsigned number in the remaining 31 bits. How exciting!</p>

<p>This function takes the excitement out of GRIB2 negative numbers.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open FILE.
<br/>
<i>write</i> Non-zero if function should write, otherwise function will read.
<br/>
<i>g2ctype</i> The type to be read or written.
<br/>
<i>var</i> Pointer to the int to be written, or pointer to the storage that gets the int read.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>11/7/22</p>
<p>Definition at line <b>41</b> of file <b>g2cio.c</b>.</p>
<p>References <b>BITSHIFT_15</b>, <b>BITSHIFT_31</b>, <b>BITSHIFT_63</b>, <b>BITSHIFT_7</b>, <b>EIGHT_BYTES</b>, <b>FOUR_BYTES</b>, <b>G2C_BYTE</b>, <b>G2C_EBADTYPE</b>, <b>G2C_EFILE</b>, <b>G2C_EINVAL</b>, <b>G2C_INT</b>, <b>G2C_INT64</b>, <b>G2C_NOERROR</b>, <b>G2C_SHORT</b>, <b>G2C_UBYTE</b>, <b>G2C_UINT</b>, <b>G2C_UINT64</b>, <b>G2C_USHORT</b>, <b>hton64</b>, <b>ntoh64</b>, <b>ONE_BYTE</b>, and <b>TWO_BYTES</b>.</p>
<p>Referenced by <b>g2c_file_io_byte()</b>, <b>g2c_file_io_int()</b>, <b>g2c_file_io_longlong()</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ulonglong()</b>, and <b>g2c_file_io_ushort()</b>.</p> <h3>int g2c_file_io_byte (FILE * f, int write, char * var)</h3>
<p>Read or write a big-endian signed byte to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the byte.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>316</b> of file <b>g2cio.c</b>.</p>
<p>References <b>G2C_BYTE</b>, and <b>g2c_file_io()</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>.</p> <h3>int g2c_file_io_int (FILE * f, int write, int * var)</h3>
<p>Read or write a big-endian 4-byte signed int to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the int.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/7/22</p>
<p>Definition at line <b>230</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_INT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>.</p> <h3>int g2c_file_io_longlong (FILE * f, int write, long long * var)</h3>
<p>Read or write a big-endian signed long long to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the long long.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>359</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_INT64</b>.</p> <h3>int g2c_file_io_short (FILE * f, int write, short * var)</h3>
<p>Read or write a big-endian signed short to an open GRIB2 file, with conversion between native and big-endian format, and special GRIB2 handling of negative numbers.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the short.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>273</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_SHORT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_start_index_record()</b>, and <b>g2c_start_index_record_lf()</b>.</p> <h3>int g2c_file_io_template (FILE * f, int rw_flag, int map, long long int * template_value)</h3>
<p>Read or write a big-endian 4-byte int or unsigned int from or to an open file, with conversion between native and big-endian format, and handling of GRIB negative numbers. This is for template values.</p>

<p>With template values, if the map value is negative, then the template value may be negative.</p>

<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open FILE.
<br/>
<i>rw_flag</i> Non-zero if function should write, otherwise function will read.
<br/>
<i>map</i> The map value for this template item.
<br/>
<i>template_value</i> Pointer to the template value to be written, or pointer to the storage that gets the templage value read.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/7/22</p>
<p>Definition at line <b>408</b> of file <b>g2cio.c</b>.</p>
<p>References <b>FOUR_BYTES</b>, <b>G2C_EBADTEMPLATE</b>, <b>g2c_file_io_byte()</b>, <b>g2c_file_io_int()</b>, <b>g2c_file_io_short()</b>, <b>g2c_file_io_ubyte()</b>, <b>g2c_file_io_uint()</b>, <b>g2c_file_io_ushort()</b>, <b>G2C_NOERROR</b>, <b>ONE_BYTE</b>, and <b>TWO_BYTES</b>.</p>
<p>Referenced by <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, and <b>g2c_rw_section5_metadata()</b>.</p> <h3>int g2c_file_io_ubyte (FILE * f, int write, unsigned char * var)</h3>
<p>Read or write a big-endian unsigned byte to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned byte.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>337</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_UBYTE</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_open_index()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section6_metadata()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_write_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>int g2c_file_io_uint (FILE * f, int write, unsigned int * var)</h3>
<p>Read or write a big-endian 4-byte unsigned int to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned int.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/7/22</p>
<p>Definition at line <b>251</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_UINT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_open_index()</b>, <b>g2c_rw_section1_metadata()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section5_metadata()</b>, <b>g2c_start_index1_record()</b>, <b>g2c_start_index_record()</b>, <b>g2c_start_index_record_lf()</b>, <b>g2c_write_index()</b>, and <b>read_msg_metadata()</b>.</p> <h3>int g2c_file_io_ulonglong (FILE * f, int write, unsigned long long * var)</h3>
<p>Read or write a big-endian unsigned long long to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned long long.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>380</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_UINT64</b>.</p>
<p>Referenced by <b>g2c_start_index_record()</b>, and <b>g2c_start_index_record_lf()</b>.</p> <h3>int g2c_file_io_ushort (FILE * f, int write, unsigned short * var)</h3>
<p>Read or write a big-endian unsigned short to an open GRIB2 file, with conversion between native and big-endian format.</p>
<p><b>Parameters</b></p>
<p><i>f</i> Pointer to the open GRIB2 FILE.
<br/>
<i>write</i> Non-zero to write, zero to read.
<br/>
<i>var</i> Pointer to the unsigned short.</p>
<p><b>Returns</b></p> <ul> <li>:: G2C_NOERROR No error.</li> <li>:: G2C_EINVAL Invalid input.</li> <li>:: G2C_EFILE Error reading/writing file.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett 11/13/22</p>
<p>Definition at line <b>294</b> of file <b>g2cio.c</b>.</p>
<p>References <b>g2c_file_io()</b>, and <b>G2C_USHORT</b>.</p>
<p>Referenced by <b>g2c_file_io_template()</b>, <b>g2c_rw_section3_metadata()</b>, <b>g2c_rw_section4_metadata()</b>, and <b>g2c_rw_section5_metadata()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
