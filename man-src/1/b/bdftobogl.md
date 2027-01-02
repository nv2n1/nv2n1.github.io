---
title: "bdftobogl(1)"
name: "bdftobogl"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bdftobogl/"
description: "bdftobogl – bogl/bterm font convertor"
---

<p>bdftobogl – bogl/bterm font convertor</p> <h2>SYNOPSIS</h2>
<p>bdftobogl font.bdf &gt; font.c</p><p>bdftobogl -b font.bdf &gt; font.bgf</p><h2>DESCRIPTION</h2>
<p><b>bdftobogl</b> is a conversion program for <b>BOGL</b> fonts. By default it generates a C source file containing the converted <b>BDF</b> font.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Generate a <b>.bgf</b> font (for <b>bterm</b>) instead of C source.</dd>
</dl> <h2>NOTES</h2>
<p>On Debian systems, one appropriate BDF font can be found in the <b>bf-utf-source</b> package.</p> <h2>SEE ALSO</h2>
<p><b>bterm</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Jacobowitz &lt;dan@debian.org&gt;.</p>
