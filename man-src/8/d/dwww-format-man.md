---
title: "dwww-format-man(8)"
name: "dwww-format-man"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-format-man/"
description: "dwww-format-man – batch format manual pages for dwww"
---

<p>dwww-format-man – batch format manual pages for dwww</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-format-man [-v|--verbose] directory ...</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-format-man</b> looks for manual pages in the directories named on the command line. It formats each manual page, and puts the formatted version into the dwww document cache. System administrator's can run <b>dwww-format-man</b> if they want to make it faster to retrieve manual pages via dwww. If <b>dwww-format-man</b> is not run, dwww will automatically format manual pages not in its cache. Long pages take a few moments to format, but rarely so slow that it is worth running.</p>
<p><b>dwww-format-man</b> runs <b>dwww-convert</b>(8) with privileges of DWWW_CGIUSER (see <b>dwww</b>(7)).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print each processed file name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-convert</b>(8).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius &lt;liw@iki.fi&gt;. Slightly modified by Robert Luberda &lt;robert@debian.org&gt;. <br/> See <b>dwww</b>(7) for copyrights and stuff.</p>
