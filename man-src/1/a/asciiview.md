---
title: "asciiview(1)"
name: "asciiview"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asciiview/"
description: "aview – A high quality ASCII art image viewer"
---

<p>aview – A high quality ASCII art image viewer</p> <h2>SYNOPSIS</h2>
<pre><code>aview [options] filename.p[ngbp]m
asciiview [options] filename.xxx</code></pre><h2>DESCRIPTION</h2>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>aview/asciiview</b> is an image viewer which displays the images in ASCII art...</p>
<p><b>aview</b> supports zooming/unzooming, three dithering modes, inversion, contrast, brightness, gamma control and can save into many formats (html, text, ansi, more/less etc.).</p>
<p><b>aview</b> can only show files in the PNM file format. But <b>asciiview</b> automatically converts the file formats to PNM (with extern programs like NetPBM and ImageMagick) and then runs <b>aview</b>.</p>
<p>It supports the usual aalib drivers (e.g. slang, x11 and stdout) as well as the mousedrivers X11 and gpm.</p> <h2>CONTROLS</h2>
<dl> 
<dt><b>a</b>,<b>w</b>,<b>d</b>,<b>x</b></dt> 
<dd>Move the image one row/column.</dd> 
<dt><b>A</b>,<b>W</b>,<b>D</b>,<b>X</b></dt> 
<dd>Move the image one page.</dd> 
<dt><b>Z</b>,<b>+</b></dt> 
<dd>Zoom in.</dd> 
<dt><b>z</b>,<b>-</b></dt> 
<dd>Zoom out.</dd> 
<dt><b>s</b></dt> 
<dd>Save image.</dd> 
<dt><b>m</b></dt> 
<dd>Change dithering mode.</dd> 
<dt><b>q</b></dt> 
<dd>Quit the viewer.</dd> 
<dt><b>i</b></dt> 
<dd>Turn inversion on.</dd> 
<dt><b>I</b></dt> 
<dd>Turn inversion off.</dd> 
<dt><b>u</b></dt> 
<dd>Select attributes.</dd> 
<dt><b>f</b></dt> 
<dd>Select font.</dd> 
<dt><b>SPACE</b></dt> 
<dd>Redraw screen.</dd> 
<dt><b>.</b></dt> 
<dd>Increase contrast (dot).</dd> 
<dt><b>,</b></dt> 
<dd>Decrease contrast (comma).</dd> 
<dt><b>'</b></dt> 
<dd>Increase gamma (single quote).</dd> 
<dt><b>;</b></dt> 
<dd>Decrease gamma (semicolon).</dd> 
<dt><b>&gt;</b></dt> 
<dd>Increase brightness.</dd> 
<dt><b>&lt;</b></dt> 
<dd>Decrease brightness.</dd>
</dl> <h2>OPTIONS</h2>
<p>For a complete description, type <b>aview --help</b>. This shows all options.</p> <h2>BUGS</h2>
<p>Please report any bugs you find to Jan Hubicka &lt;hubicka@freesoft.cz&gt;.</p> <h2>LICENSE</h2>
<p><b>aview</b> is covered by the GNU General Public License (GPL).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aafire/">aafire</a></b>(1), <b><a href="/docs/linux/man/1-aainfo/">aainfo</a></b>(1), <b><a href="/docs/linux/man/1-aasavefont/">aasavefont</a></b>(1), <b><a href="/docs/linux/man/1-aatest/">aatest</a></b>(1), <b>aaflip</b>(1), <b>aa3d</b>(1), <b>aatv</b>(1), <b>bb</b>(1), <b>xaos</b>(6).</p> <h2>AUTHOR</h2>
<p>Jan Hubicka &lt;hubicka@freesoft.cz&gt;</p>
<p>This manual page was written by Michael Bramer &lt;grisu@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
