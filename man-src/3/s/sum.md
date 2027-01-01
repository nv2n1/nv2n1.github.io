---
title: "sum(3)"
name: "sum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sum/"
description: "sum – Calculate a sum(1) compatible checksum"
---

<p>sum – Calculate a <a href="/docs/linux/man/1-sum/">sum</a>(1) compatible checksum</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require sum ?1.1.3?</p><p>::crc::sum ?-bsd | -sysv? ?-format fmt? ?-chunksize size? [ -filename file | -channel chan | string ]</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a Tcl-only implementation of the <a href="/docs/linux/man/1-sum/">sum</a>(1) command which calculates a 16 bit checksum value from the input data. The BSD sum algorithm is used by default but the SysV algorithm is also available.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::crc::sum</b> ?<i>-bsd</i> | <i>-sysv</i>? ?<i>-format fmt</i>? ?<i>-chunksize size</i>? [ <i>-filename file</i> | <i>-channel chan</i> | <i>string</i> ]</dt> 
<dd>The command takes string data or a file name or a channel and returns a checksum value calculated using the <b><a href="/docs/linux/man/1-sum/">sum</a>(1)</b> algorithm. The result is formatted using the <i>format</i>(3tcl) specifier provided or as an unsigned integer (%u) by default.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-sysv</dt> 
<dd>The SysV algorithm is fairly naive. The byte values are summed and any overflow is discarded. The lowest 16 bits are returned as the checksum. Input with the same content but different ordering will give the same result.</dd> 
<dt>-bsd</dt> 
<dd>This algorithm is similar to the SysV version but includes a bit rotation step which provides a dependency on the order of the data values.</dd> 
<dt>-filename <i>name</i></dt> 
<dd>Return a checksum for the file contents instead of for parameter data.</dd> 
<dt>-channel <i>chan</i></dt> 
<dd>Return a checksum for the contents of the specified channel. The channel must be open for reading and should be configured for binary translation. The channel will no be closed on completion.</dd> 
<dt>-chunksize <i>size</i></dt> 
<dd>Set the block size used when reading data from either files or channels. This value defaults to 4096.</dd> 
<dt>-format <i>string</i></dt> 
<dd>Return the checksum using an alternative format template.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% crc::sum &quot;Hello, World!&quot;
37287
</pre>  <pre>% crc::sum -format 0x%X &quot;Hello, World!&quot;
0x91A7
</pre>  <pre>% crc::sum -file sum.tcl
13392
</pre> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>crc</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>cksum(3tcl), crc32(3tcl), <a href="/docs/linux/man/1-sum/">sum</a>(1)</p> <h2>KEYWORDS</h2>
<p>checksum, cksum, crc, crc32, cyclic redundancy check, data integrity, security, sum</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
