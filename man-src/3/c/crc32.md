---
title: "crc32(3)"
name: "crc32"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crc32/"
description: "crc32 – Perform a 32bit Cyclic Redundancy Check"
---

<p>crc32 – Perform a 32bit Cyclic Redundancy Check</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require crc32 ?1.3.4?</p><p>::crc::crc32 ?-format format? ?-seed value? [ -channel chan | -filename file | message ]</p><p>::crc::Crc32Init ?seed?</p><p>::crc::Crc32Update token data</p><p>::crc::Crc32Final token</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a Tcl implementation of the CRC-32 algorithm based upon information provided at http://www.naaccr.org/standard/crc32/document.html If either the <b>critcl</b> package or the <b>Trf</b> package are available then a compiled version may be used internally to accelerate the checksum calculation.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::crc::crc32</b> ?-format <i>format</i>? ?-seed <i>value</i>? [ <i>-channel chan</i> | <i>-filename file</i> | <i>message</i> ]</dt> 
<dd>The command takes either string data or a channel or file name and returns a checksum value calculated using the CRC-32 algorithm. The result is formatted using the <i>format</i>(3tcl) specifier provided. The default is to return the value as an unsigned integer (format %u).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-channel <i>name</i></dt> 
<dd>Return a checksum for the data read from a channel. The command will read data from the channel until the <b>eof</b> is true. If you need to be able to process events during this calculation see the <b>PROGRAMMING INTERFACE</b> section</dd> 
<dt>-filename <i>name</i></dt> 
<dd>This is a convenience option that opens the specified file, sets the encoding to binary and then acts as if the <i>-channel</i> option had been used. The file is closed on completion.</dd> 
<dt>-format <i>string</i></dt> 
<dd>Return the checksum using an alternative format template.</dd> 
<dt>-seed <i>value</i></dt> 
<dd>Select an alternative seed value for the CRC calculation. The default is 0xffffffff. This can be useful for calculating the CRC for data structures without first converting the whole structure into a string. The CRC of the previous member can be used as the seed for calculating the CRC of the next member. Note that the crc32 algorithm includes a final XOR step. If incremental processing is desired then this must be undone before using the output of the algorithm as the seed for further processing. A simpler alternative is to use the <b>PROGRAMMING INTERFACE</b> which is intended for this mode of operation.</dd>
</dl> <h2>PROGRAMMING INTERFACE</h2>
<p>The CRC-32 package implements the checksum using a context variable to which additional data can be added at any time. This is expecially useful in an event based environment such as a Tk application or a web server package. Data to be checksummed may be handled incrementally during a <b>fileevent</b> handler in discrete chunks. This can improve the interactive nature of a GUI application and can help to avoid excessive memory consumption.</p>
<dl> 
<dt><b>::crc::Crc32Init</b> ?<i>seed</i>?</dt> 
<dd>Begins a new CRC32 context. Returns a token ID that must be used for the remaining functions. An optional seed may be specified if required.</dd> 
<dt><b>::crc::Crc32Update</b> <i>token</i> <i>data</i></dt> 
<dd>Add data to the checksum identified by token. Calling <i>Crc32Update $token &quot;abcd&quot;</i> is equivalent to calling <i>Crc32Update $token &quot;ab&quot;</i> followed by <i>Crc32Update $token &quot;cb&quot;</i>. See <b>EXAMPLES</b>.</dd> 
<dt><b>::crc::Crc32Final</b> <i>token</i></dt> 
<dd>Returns the checksum value and releases any resources held by this token. Once this command completes the token will be invalid. The result is a 32 bit integer value.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% crc::crc32 &quot;Hello, World!&quot;
3964322768
</pre>  <pre>% crc::crc32 -format 0x%X &quot;Hello, World!&quot;
0xEC4AC3D0
</pre>  <pre>% crc::crc32 -file crc32.tcl
483919716
</pre>  <pre>% set tok [crc::Crc32Init]
% crc::Crc32Update $tok &quot;Hello, &quot;
% crc::Crc32Update $tok &quot;World!&quot;
% crc::Crc32Final $tok
3964322768
</pre> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>crc</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>cksum(3tcl), crc16(3tcl), sum(3tcl)</p> <h2>KEYWORDS</h2>
<p>checksum, cksum, crc, crc32, cyclic redundancy check, data integrity, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts
</pre>
