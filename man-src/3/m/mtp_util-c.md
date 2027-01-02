---
title: "mtp_util.c(3)"
name: "mtp_util-c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_util-c/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;errno.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;string.h&gt;
#include 'config.h'
#include 'libmtp.h'
#include 'util.h'</code></pre><h3>Functions</h3><pre><code>void device_unknown (const int dev_number, const int id_vendor, const int id_product)
void data_dump (FILE *f, void *buf, uint32_t n)
void data_dump_ascii (FILE *f, void *buf, uint32_t n, uint32_t dump_boundry)
char * strndup (const char *s, size_t n)</code></pre><h2>Detailed Description</h2>
<p>This file contains generic utility functions such as can be used for debugging for example.</p>

<p>Copyright (C) 2005-2007 Linus Walleij triad@df.lth.se</p>

<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>

<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>

<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>Function Documentation</h2> <h3>void data_dump (FILE * f, void * buf, uint32_t n)</h3>
<p>This dumps out a number of bytes to a textual, hexadecimal dump.</p>

<p><b>Parameters</b></p>
<p><i>f</i> the file to dump to (e.g. stdout or stderr)
<br/>
<i>buf</i> a pointer to the buffer containing the bytes to be dumped out in hex
<br/>
<i>n</i> the number of bytes to dump from this buffer</p> <h3>void data_dump_ascii (FILE * f, void * buf, uint32_t n, uint32_t dump_boundry)</h3>
<p>This dumps out a number of bytes to a textual, hexadecimal dump, and also prints out the string ASCII representation for each line of bytes. It will also print the memory address offset from a certain boundry.</p>

<p><b>Parameters</b></p>
<p><i>f</i> the file to dump to (e.g. stdout or stderr)
<br/>
<i>buf</i> a pointer to the buffer containing the bytes to be dumped out in hex
<br/>
<i>n</i> the number of bytes to dump from this buffer
<br/>
<i>dump_boundry</i> the address offset to start at (usually 0)</p> <h3>void device_unknown (const int dev_number, const int id_vendor, const int id_product)</h3>
<p>This prints to stdout info about device being UNKNOWN, its ids, and libmtp's version number.</p>

<p><b>Parameters</b></p>
<p><i>dev_number</i> the device number
<br/>
<i>id_vendor</i> vendor ID from the usb_device_desc struct
<br/>
<i>id_product</i> product ID from the usb_device_desc struct</p>
<p>Referenced by <b>LIBMTP_Detect_Raw_Devices()</b>, and <b>LIBMTP_Detect_Raw_Devices()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
