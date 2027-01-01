---
title: "yencode(3)"
name: "yencode"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yencode/"
description: "yencode – Y-encode/decode binary data"
---

<p>yencode – Y-encode/decode binary data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require yencode ?1.1.4?</p><p>::yencode::encode string</p><p>::yencode::decode string</p><pre><code>::yencode::yencode ?-name string? ?-line integer? ?-crc32 boolean? (-file filename | ?--? string)
::yencode::ydecode (-file filename | ?--? string)
</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a Tcl-only implementation of the yEnc file encoding. This is a recently introduced method of encoding binary files for transmission through Usenet. This encoding packs binary data into a format that requires an 8-bit clean transmission layer but that escapes characters special to the <i>NNTP</i> posting protocols. See <i>http://www.yenc.org/</i> for details concerning the algorithm.</p>
<dl> 
<dt><b>::yencode::encode</b> <i>string</i></dt> 
<dd>returns the yEnc encoded data.</dd> 
<dt><b>::yencode::decode</b> <i>string</i></dt> 
<dd>Decodes the given yEnc encoded data.</dd> 
<dt><b>::yencode::yencode</b> ?<b>-name</b> <i>string</i>? ?<b>-line</b> <i>integer</i>? ?<b>-crc32</b> <i>boolean</i>? (<b>-file</b> <i>filename</i> | ?<b>--</b>? <i>string</i>)</dt> 
<dd>Encode a file or block of data.</dd> 
<dt><b>::yencode::ydecode</b> (<b>-file</b> <i>filename</i> | ?<b>--</b>? <i>string</i>)</dt> 
<dd>Decode a file or block of data. A file may contain more than one embedded file so the result is a list where each element is a three element list of filename, file size and data.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-filename name</dt> 
<dd>Cause the yencode or ydecode commands to read their data from the named file rather that taking a string parameter.</dd> 
<dt>-name string</dt> 
<dd>The encoded data header line contains the suggested file name to be used when unpacking the data. Use this option to change this from the default of &quot;data.dat&quot;.</dd> 
<dt>-line integer</dt> 
<dd>The yencoded data header line contains records the line length used during the encoding. Use this option to select a line length other that the default of 128. Note that NNTP imposes a 1000 character line length limit and some gateways may have trouble with more than 255 characters per line.</dd> 
<dt>-crc32 boolean</dt> 
<dd>The yEnc specification recommends the inclusion of a cyclic redundancy check value in the footer. Use this option to change the default from <i>true</i> to <i>false</i>.</dd>
</dl>
 <pre>% set d [yencode::yencode -file testfile.txt]
=ybegin line=128 size=584 name=testfile.txt
 -o- data not shown -o-
=yend size=584 crc32=ded29f4f
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>http://www.yenc.org/yenc-draft.1.3.txt</i></dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>base64</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>encoding, yEnc, ydecode, yencode</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts
</pre>
