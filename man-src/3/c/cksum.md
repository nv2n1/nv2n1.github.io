---
title: "cksum(3)"
name: "cksum"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cksum/"
description: "cksum – Calculate a cksum(1) compatible checksum"
---

<p>cksum – Calculate a <a href="/docs/linux/man/1-cksum/">cksum</a>(1) compatible checksum</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require cksum ?1.1.5?</p><p>::crc::cksum ?-format format? ?-chunksize size? [ -channel chan | -filename file | string ]</p><p>::crc::CksumInit</p><p>::crc::CksumUpdate token data</p><p>::crc::CksumFinal token</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a Tcl implementation of the <a href="/docs/linux/man/1-cksum/">cksum</a>(1) algorithm based upon information provided at in the GNU implementation of this program as part of the GNU Textutils 2.0 package.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::crc::cksum</b> ?<i>-format format</i>? ?<i>-chunksize size</i>? [ <i>-channel chan</i> | <i>-filename file</i> | <i>string</i> ]</dt> 
<dd>The command takes string data or a channel or file name and returns a checksum value calculated using the <b><a href="/docs/linux/man/1-cksum/">cksum</a>(1)</b> algorithm. The result is formatted using the <i>format</i>(3tcl) specifier provided or as an unsigned integer (%u) by default.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-channel <i>name</i></dt> 
<dd>Return a checksum for the data read from a channel. The command will read data from the channel until the <b>eof</b> is true. If you need to be able to process events during this calculation see the <b>PROGRAMMING INTERFACE</b> section</dd> 
<dt>-filename <i>name</i></dt> 
<dd>This is a convenience option that opens the specified file, sets the encoding to binary and then acts as if the <i>-channel</i> option had been used. The file is closed on completion.</dd> 
<dt>-format <i>string</i></dt> 
<dd>Return the checksum using an alternative format template.</dd>
</dl> <h2>PROGRAMMING INTERFACE</h2>
<p>The cksum package implements the checksum using a context variable to which additional data can be added at any time. This is expecially useful in an event based environment such as a Tk application or a web server package. Data to be checksummed may be handled incrementally during a <b>fileevent</b> handler in discrete chunks. This can improve the interactive nature of a GUI application and can help to avoid excessive memory consumption.</p>
<dl> 
<dt><b>::crc::CksumInit</b></dt> 
<dd>Begins a new cksum context. Returns a token ID that must be used for the remaining functions. An optional seed may be specified if required.</dd> 
<dt><b>::crc::CksumUpdate</b> <i>token</i> <i>data</i></dt> 
<dd>Add data to the checksum identified by token. Calling <i>CksumUpdate $token &quot;abcd&quot;</i> is equivalent to calling <i>CksumUpdate $token &quot;ab&quot;</i> followed by <i>CksumUpdate $token &quot;cb&quot;</i>. See <b>EXAMPLES</b>.</dd> 
<dt><b>::crc::CksumFinal</b> <i>token</i></dt> 
<dd>Returns the checksum value and releases any resources held by this token. Once this command completes the token will be invalid. The result is a 32 bit integer value.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% crc::cksum &quot;Hello, World!&quot;
2609532967
</pre>  <pre>% crc::cksum -format 0x%X &quot;Hello, World!&quot;
0x9B8A5027
</pre>  <pre>% crc::cksum -file cksum.tcl
1828321145
</pre>  <pre>% set tok [crc::CksumInit]
% crc::CksumUpdate $tok &quot;Hello, &quot;
% crc::CksumUpdate $tok &quot;World!&quot;
% crc::CksumFinal $tok
2609532967
</pre> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>crc</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>crc32(3tcl), sum(3tcl)</p> <h2>KEYWORDS</h2>
<p>checksum, cksum, crc, crc32, cyclic redundancy check, data integrity, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts
</pre>
