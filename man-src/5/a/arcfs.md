---
title: "arcfs(5)"
name: "arcfs"
section: "5"
letter: "a"
url: "/docs/linux/man/5-arcfs/"
description: "ArcFS – Archive file format for the RISC OS ArcFS filesystem"
---

<p>ArcFS – Archive file format for the RISC OS ArcFS filesystem</p> <h2>CONVENTIONS</h2>
<p>Strings are given in ASCII with C-style escapes. No terminating   is present if not explicitly included.</p>
<p>Words are 32 bit little-endian numbers.</p>
<p>Half words are 16 bit little-endian numbers.</p>
<p>This document describes format version 0, for ArcFS minimum versions 0.40 and 1.00, and version 0a, for ArcFS minimum versions 0.58 and 2.17.</p>
 <h2>FORMAT</h2>
<p>The file consists of a file header, a sequence of archive headers, then a sequence of compressed files.</p>
 <h2>FILE HEADER</h2>
<p><i>File string signature</i> <br/> The string &quot;Archive&quot; followed by a zero byte.</p>
<p><i>Header length</i> <br/> Length of header info in bytes, one word, multiple of 36.</p>
<p><i>Data offset</i> <br/> Offset, in bytes, into archive at which data starts, one word.</p>
<p><i>Read-only version</i> <br/> Minimum read-only version required, multiplied by 100, one word.</p>
<p><i>Read-write version</i> <br/> Minimum read--write version required, multiplied by 100, one word.</p>
<p><i>Reserved</i> <br/> Reserved for future use, 68 bytes.</p>
 <h2>ARCHIVE HEADER</h2>
<p>The last header starts at 60+length of headers and ends at 96+length of headers. The format of each header is as follows.</p>
<p><i>Info byte</i> <br/> Object information byte, show compression method used:</p>
<pre>	0x00	end of directory marker
	0x01	object has been deleted
	0x82	stored
	0x83	packed
	0x88	crunched
	0xFF	compressed</pre>
<p><i>File name</i> <br/> File name, 11 bytes.</p>
<p><i>Full length</i> <br/> Original file length, or 0xFFFFFFFF for a directory), one word.</p>
<p><i>Load address</i> <br/> Load address of the file, or 0xFFFFFFdd for a directory), one word.</p>
<p><i>Exec address</i> <br/> Exec address of the file, or 0xdddddddd for a directory), one word.</p>
<p>File load and execution address may contain a filetype and datestamp as normal.</p>
<p>Directories can be date-stamped, the number of centiseconds since the 1st January 1900 when the directory was created are given by &amp;dddddddddd contained in the directory's load and execution addresses as shown above.</p>
<p>Archives converted from spark(5) format using ArcConv will have the same full length, compressed length, load address and execute address as they had in the Spark archive.</p>
<p><i>Attributes</i> <br/> Attributes of the file, one word. Contains the number of bits compression for crunch and compress format files and the least significant bytes contains the standard RISC OS information on file access.</p>
<p><i>Compressed length</i> <br/> Length of compressed data, or 0xFFFFFFFF for a directory, one word.</p>
<p><i>Information word</i> <br/> The top bit (definitively) indicates whether the object is a file or a directory, 0 for a file, 1 for a directory.</p>
<p>In the case of a file, the least significant 31 bits show the offset from the start of data at which the file data can be found.</p>
<p>In the case of a directory, the least significant 31 bits show the offset from the start of headers (96) at which the next object in this directory can be found, the following object being the first in the sub-directory.</p>
 <h2>FORMAT VERSION 0a</h2>
<p>This archive format is backwards compatible with versions 0.40 and 1.00, the only difference being that there is a block of catalogue information immediately prior to the start of each file's data as described below.</p>
<p>Note that this information is there to aid the recovery of most files in the event of archive corruption and is not used by ArcFS.</p>
<p>Note, also that Compact and Autocompact in release versions 1.09, 2.02 and 2.11 will compact out the catalogue information blocks, so try to avoid writing to new archives with old versions of ArcFS.</p>

<pre><i>Marker</i>
A marker to indicate the start of a file, the string &quot;FileData&quot;, not terminated.
<i>Info byte</i>
One byte, as above.
<i>Leaf name</i>
The file name, 11 bytes.
<i>Full length</i>
One word, as above.
<i>Load address</i>
One word, as above.
<i>Exec address</i>
One word, as above.
<i>Attributes</i>
One word, as above.
</pre> <h2>SEE ALSO</h2>
<p>spark(5), nspark(1)</p>
