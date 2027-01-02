---
title: "eotinfo(1)"
name: "eotinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eotinfo/"
description: "eotinfo – display data from an EOT file in a readable way"
---

<p>eotinfo – display data from an EOT file in a readable way</p> <h2>SYNOPSIS</h2>
<pre><code>eotinfo [ EOT-file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>eotinfo</b> command displays information on standard output about the given EOT file. If no argument is given, it reads the EOT file from standard input.</p>
<p>EOT (Embedded OpenType) is a binary format and this program decodes most of the information in the EOT header. It does not read the actual font data, only the EOT header.</p> <h2>SEE ALSO</h2>
<p><b>mkeot</b>(1), <b>EOT</b> (see http://www.w3.org/Submission/2008/01/)</p> <h2>BUGS</h2>
<p><b>eotinfo</b> may display incorrect names for fonts that have non-ASCII characters in their names.</p>
<p>The list of Unicode ranges and the list of Windows Code Pages is currently incomplete.</p>
