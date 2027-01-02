---
title: "gmime-uuencode(1)"
name: "gmime-uuencode"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmime-uuencode/"
description: "gmime-uuencode – encode a binary file to a text stream"
---

<p>gmime-uuencode – encode a binary file to a text stream</p> <h2>SYNOPSIS</h2>
<pre><code>gmime-uuencode [options] [ file ] name</code></pre><h2>DESCRIPTION</h2>
<p>gmime-uuencode encodes <i>file</i> to a text stream and emits that stream to standard output. If <i>file</i> is not indicated on the command line, gmime-uuencode reads from standard input instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-m</b>, <b>--base64</b></dt> 
<dd>use RFC1521 base64 encoding</dd>
</dl> <h2>AUTHOR</h2>
<p>gmime-uuencode was written by Jeffrey Stedfast. This manual page was written by Daniel Kahn Gillmor for the Debian Project (with the assistance of help2man), but may be used by others.</p> <h2>LICENSE</h2>
<p>gmime-uuencode and this manual page are both licensed under the LGPL, version 2.1 or later. On Debian systems, please see /usr/share/common-licenses/LGPL-2.1</p> <h2>SEE ALSO</h2>
<p><b>gmime-uudecode</b>(1)</p>
