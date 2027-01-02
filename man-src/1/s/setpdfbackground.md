---
title: "setpdfbackground(1)"
name: "setpdfbackground"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setpdfbackground/"
description: "setpdfbackground – Apply a background color to a PDF page"
---

<p>setpdfbackground – Apply a background color to a PDF page</p> <h2>SYNOPSIS</h2>
<pre><code> setpdfbackground [options] file.pdf pagenum color [outfile]
 Options:
   -o --order          preserve the internal PDF ordering for output
   -v --verbose        print the internal representation of the PDF
   -h --help           verbose help message
   -V --version        print CAM::PDF version</code></pre><p>The "color" is specified as 3 or 6 character hexadecimal RGB. For example, "f00" and "ff0000" both mean pure red while 999 and 999999 both mean medium gray.</p><h2>DESCRIPTION</h2>
<p>This program alters a PDF document to add a solid background color behind the page contents.</p> <h2>CAVEATS</h2>
<p>Some PDF creation programs assume a white background and draw bogus white rectangles all over the screen that you usually cannot see. If your PDF has such rectangles, you <i>can</i> sometimes fix it, but it is a pain. The best recommendation is to recreate the original PDF using a smarter library, if possible. Alternatively, you can contact Clotho Advanced Media for a commercial solution to this problem.</p> <h2>CREDIT</h2>
<p>This feature was originally requested by Brent Cowgill.</p> <h2>SEE ALSO</h2>
<p>CAM::PDF</p>
<p><i>rewritepdf</i></p> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
