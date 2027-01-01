---
title: "crc16(3)"
name: "crc16"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crc16/"
description: "crc16 – Perform a 16bit Cyclic Redundancy Check"
---

<p>crc16 – Perform a 16bit Cyclic Redundancy Check</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require crc16 ?1.1.5?</p><p>::crc::crc16 ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::crc16 ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::crc-ccitt ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::crc-ccitt ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::xmodem ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::xmodem ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::kermit ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::kermit ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::modbus ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::modbus ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::mcrf4xx ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::mcrf4xx ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::genibus ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::genibus ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::crc-x25 ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::crc-x25 ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::crc-sdlc ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::crc-sdlc ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::crc-usb ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::crc-usb ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::buypass ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::buypass ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::umts ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::umts ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::gsm ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::gsm ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::unknown2 ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::unknown2 ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::maxim ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::maxim ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::unknown3 ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::unknown3 ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::unknown4 ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::unknown4 ?-format format? ?-seed value? ?-implementation procname? -filename file</p><p>::crc::cms ?-format format? ?-seed value? ?-implementation procname? -- message</p><p>::crc::cms ?-format format? ?-seed value? ?-implementation procname? -filename file</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a Tcl-only implementation of the CRC algorithms based upon information provided at http://www.microconsultants.com/tips/crc/crc.txt There are a number of permutations available for calculating CRC checksums and this package can handle all of them. Defaults are set up for the most common cases.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::crc::crc16</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::crc16</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::crc-ccitt</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::crc-ccitt</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::xmodem</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::xmodem</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::kermit</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::kermit</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::modbus</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::modbus</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::mcrf4xx</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::mcrf4xx</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::genibus</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::genibus</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::crc-x25</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::crc-x25</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::crc-sdlc</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::crc-sdlc</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::crc-usb</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::crc-usb</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::buypass</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::buypass</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::umts</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::umts</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::gsm</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::gsm</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::unknown2</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::unknown2</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::maxim</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::maxim</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::unknown3</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::unknown3</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::unknown4</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::unknown4</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
 
<dt><b>::crc::cms</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? <b>--</b> <i>message</i></dt> 
 
<dt><b>::crc::cms</b> ?-format <i>format</i>? ?-seed <i>value</i>? ?-implementation <i>procname</i>? -filename <i>file</i></dt> 
<dd>The command takes either string data or a file name and returns a checksum value calculated using the CRC algorithm. The command used sets up the CRC polynomial, initial value and bit ordering for the desired standard checksum calculation. The result is formatted using the <i>format</i>(3tcl) specifier provided or as an unsigned integer (%u) by default. <p>A number of common polynomials are in use with the CRC algorithm and the most commonly used of these are included in this package. For convenience each of these has a command alias in the crc namespace.</p> <p>It is possible to implement the CRC-32 checksum using this crc16 package as the implementation is sufficiently generic to extend to 32 bit checksums. As an example this has been done already - however this is not the fastest method to implement this algorithm in Tcl and a separate <b>crc32</b> package is available.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-filename <i>name</i></dt> 
<dd>Return a checksum for the file contents instead of for parameter data.</dd> 
<dt>-format <i>string</i></dt> 
<dd>Return the checksum using an alternative format template.</dd> 
<dt>-seed <i>value</i></dt> 
<dd>Select an alternative seed value for the CRC calculation. The default is 0 for the CRC16 calculation and 0xFFFF for the CCITT version. This can be useful for calculating the CRC for data structures without first converting the whole structure into a string. The CRC of the previous member can be used as the seed for calculating the CRC of the next member. It is also used for accumulating a checksum from fragments of a large message (or file)</dd> 
<dt>-implementation <i>procname</i></dt> 
<dd>This hook is provided to allow users to provide their own implementation (perhaps a C compiled extension). The procedure specfied is called with two parameters. The first is the data to be checksummed and the second is the seed value. An integer is expected as the result. <p>The package provides some implementations of standard CRC polynomials for the XMODEM, CCITT and the usual CRC-16 checksum. For convenience, additional commands have been provided that make use of these implementations.</p> </dd> 
<dt>--</dt> 
<dd>Terminate option processing. Please note that using the option termination flag is important when processing data from parameters. If the binary data looks like one of the options given above then the data will be read as an option if this marker is not included. Always use the <i>--</i> option termination flag before giving the data argument.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% crc::crc16 -- &quot;Hello, World!&quot;
64077
</pre>  <pre>% crc::crc-ccitt -- &quot;Hello, World!&quot;
26586
</pre>  <pre>% crc::crc16 -format 0x%X -- &quot;Hello, World!&quot;
0xFA4D
</pre>  <pre>% crc::crc16 -file crc16.tcl
51675
</pre> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>crc</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>cksum(3tcl), crc32(3tcl), sum(3tcl)</p> <h2>KEYWORDS</h2>
<p>checksum, cksum, crc, crc16, crc32, cyclic redundancy check, data integrity, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, 2017, Pat Thoyts
</pre>
