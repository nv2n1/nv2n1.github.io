---
title: "gmime-uudecode(1)"
name: "gmime-uudecode"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmime-uudecode/"
description: "gmime-uudecode – decode a uuencoded stream to its binary form"
---

<p>gmime-uudecode – decode a uuencoded stream to its binary form</p> <h2>SYNOPSIS</h2>
<pre><code>gmime-uudecode [options] [ file ]...</code></pre><h2>DESCRIPTION</h2>
<p>gmime-uudecode decodes one or more <i>file</i>s from their form as a uuencoded text stream, and writes them to the filesystem, setting their modes as indicated in the stream. If no <i>file</i> is specified, gmime-uudecode reads from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>output to FILE instead of the filename indicated by the stream</dd>
</dl> <h2>AUTHOR</h2>
<p>gmime-uudecode was written by Jeffrey Stedfast. This manual page was written by Daniel Kahn Gillmor for the Debian Project (with the assistance of help2man), but may be used by others.</p> <h2>LICENSE</h2>
<p>gmime-uuencode and this manual page are both licensed under the LGPL, version 2.1 or later. On Debian systems, please see /usr/share/common-licenses/LGPL-2.1</p> <h2>SEE ALSO</h2>
<p><b>gmime-uuencode</b>(1)</p>
