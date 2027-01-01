---
title: "uuencode(3)"
name: "uuencode"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uuencode/"
description: "uuencode – UU-encode/decode binary data"
---

<p>uuencode – UU-encode/decode binary data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require uuencode ?1.1.6?</p><p>::uuencode::encode string</p><p>::uuencode::decode string</p><pre><code>::uuencode::uuencode ?-name string? ?-mode octal? (-file filename | ?--? string)
::uuencode::uudecode (-file filename | ?--? string)
</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a Tcl-only implementation of the <b><a href="/docs/linux/man/1-uuencode/">uuencode</a>(1)</b> and <b><a href="/docs/linux/man/1-uudecode/">uudecode</a>(1)</b> commands. This encoding packs binary data into printable ASCII characters.</p>
<dl> 
<dt><b>::uuencode::encode</b> <i>string</i></dt> 
<dd>returns the uuencoded data. This will encode all the data passed in even if this is longer than the uuencode maximum line length. If the number of input bytes is not a multiple of 3 then additional 0 bytes are added to pad the string.</dd> 
<dt><b>::uuencode::decode</b> <i>string</i></dt> 
<dd>Decodes the given encoded data. This will return any padding characters as well and it is the callers responsibility to deal with handling the actual length of the encoded data. (see uuencode).</dd> 
<dt><b>::uuencode::uuencode</b> ?<b>-name</b> <i>string</i>? ?<b>-mode</b> <i>octal</i>? (<b>-file</b> <i>filename</i> | ?<b>--</b>? <i>string</i>)</dt> 
 
<dt><b>::uuencode::uudecode</b> (<b>-file</b> <i>filename</i> | ?<b>--</b>? <i>string</i>)</dt> 
<dd>UUDecode a file or block of data. A file may contain more than one embedded file so the result is a list where each element is a three element list of filename, mode value and data.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-filename name</dt> 
<dd>Cause the uuencode or uudecode commands to read their data from the named file rather that taking a string parameter.</dd> 
<dt>-name string</dt> 
<dd>The uuencoded data header line contains the suggested file name to be used when unpacking the data. Use this option to change this from the default of &quot;data.dat&quot;.</dd> 
<dt>-mode octal</dt> 
<dd>The uuencoded data header line contains a suggested permissions bit pattern expressed as an octal string. To change the default of 0644 you can set this option. For instance, 0755 would be suitable for an executable. See <b><a href="/docs/linux/man/1-chmod/">chmod</a>(1)</b>.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% set d [uuencode::encode &quot;Hello World!&quot;]
2&amp;5L;&amp;\\@5V]R;&amp;0A
</pre>  <pre>% uuencode::uudecode $d
Hello World!
</pre>  <pre>% set d [uuencode::uuencode -name hello.txt &quot;Hello World&quot;]
begin 644 hello.txt
+2&amp;5L;&amp;\@5V]R;&amp;0`
`
end
</pre>  <pre>% uuencode::uudecode $d
{hello.txt 644 {Hello World}}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>base64</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>encoding, uuencode</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts
</pre>
