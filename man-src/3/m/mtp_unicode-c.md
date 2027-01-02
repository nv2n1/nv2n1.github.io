---
title: "mtp_unicode.c(3)"
name: "mtp_unicode-c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_unicode-c/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'config.h'
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include 'libmtp.h'
#include 'unicode.h'
#include 'util.h'
#include 'ptp.h'</code></pre><h3>Macros</h3><pre><code>#define STRING_BUFFER_LENGTH 1024</code></pre><h3>Functions</h3><pre><code>int ucs2_strlen (uint16_t const *const unicstr)
char * utf16_to_utf8 (LIBMTP_mtpdevice_t *device, const uint16_t *unicstr)
uint16_t * utf8_to_utf16 (LIBMTP_mtpdevice_t *device, const char *localstr)
void strip_7bit_from_utf8 (char *str)</code></pre><h2>Detailed Description</h2>
<p>This file contains general Unicode string manipulation functions. It mainly consist of functions for converting between UCS-2 (used on the devices) and UTF-8 (used by several applications).</p>

<p>For a deeper understanding of Unicode encoding formats see the Wikipedia entries for UTF-16/UCS-2 and UTF-8.</p>

<p>Copyright (C) 2005-2009 Linus Walleij triad@df.lth.se</p>

<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>

<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>

<p>You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>Macro Definition Documentation</h2> <h3>#define STRING_BUFFER_LENGTH 1024</h3>
<p>The size of the buffer (in characters) used for creating string copies.</p>
<p>Referenced by <b>utf16_to_utf8()</b>, and <b>utf8_to_utf16()</b>.</p> <h2>Function Documentation</h2> <h3>void strip_7bit_from_utf8 (char * str)</h3>
<p>This helper function simply removes any consecutive chars</p>

<p>0x7F and replace then with an underscore. In UTF-8 consecutive chars &gt; 0x7F represent one single character so it has to be done like this (and it's elegant). It will only shrink the string in size so no copying is needed.</p>
<p>Referenced by <b>LIBMTP_Create_Folder()</b>.</p> <h3>int ucs2_strlen (uint16_t const *const unicstr)</h3>
<p>Gets the length (in characters, not bytes) of a unicode UCS-2 string, eg a string which physically is 0x00 0x41 0x00 0x00 will return a value of 1.</p>

<p><b>Parameters</b></p>
<p><i>unicstr</i> a UCS-2 Unicode string</p>
<p><b>Returns</b></p>
<p>the length of the string, in number of characters. If you want to know the length in bytes, multiply this by two and add two (for zero terminator).</p>
<p>Referenced by <b>utf16_to_utf8()</b>, and <b>utf8_to_utf16()</b>.</p> <h3>char * utf16_to_utf8 (<b>LIBMTP_mtpdevice_t</b> * device, const uint16_t * unicstr)</h3>
<p>Converts a big-endian UTF-16 2-byte string to a UTF-8 string. Actually just a UCS-2 internal conversion routine that strips off the BOM if there is one.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the current device.
<br/>
<i>unicstr</i> the UTF-16 unicode string to convert</p>
<p><b>Returns</b></p>
<p>a UTF-8 string.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>, <b>STRING_BUFFER_LENGTH</b>, and <b>ucs2_strlen()</b>.</p> <h3>uint16_t * utf8_to_utf16 (<b>LIBMTP_mtpdevice_t</b> * device, const char * localstr)</h3>
<p>Converts a UTF-8 string to a big-endian UTF-16 2-byte string Actually just a UCS-2 internal conversion.</p>

<p><b>Parameters</b></p>
<p><i>device</i> a pointer to the current device.
<br/>
<i>localstr</i> the UTF-8 unicode string to convert</p>
<p><b>Returns</b></p>
<p>a UTF-16 string.</p>
<p>References <b>LIBMTP_mtpdevice_struct::params</b>, <b>STRING_BUFFER_LENGTH</b>, and <b>ucs2_strlen()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
