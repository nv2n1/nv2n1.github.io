---
title: "ftdiff(1)"
name: "ftdiff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftdiff/"
description: "ftdiff – compare font hinting modes"
---

<p>ftdiff – compare font hinting modes</p> <h2>SYNOPSIS</h2>
<pre><code>ftdiff [options] font ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ftdiff</b> displays text in three columns, using the font or fonts given on the command line, and applies different FreeType hinting modes to each column.</p>
<dl> 
<dt><b>font</b></dt> 
<dd>The font file(s) to display. For Type 1 font files, <b>ftdiff</b> also tries to attach the corresponding metrics file (with extension `.afm' or `.pfm').</dd>
</dl>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b><i> W</i><b>x</b><i>H</i></dt> 
<dd>Set the window width to <i>W</i> px, the height to <i>H</i> px (default: 640 x 480).</dd> 
<dt><b>-r</b><i> r</i></dt> 
<dd>Use resolution <i>r</i> dpi (default: 72dpi).</dd> 
<dt><b>-s</b><i> s</i></dt> 
<dd>Set character size to <i>s</i> points (default: 16pt).</dd> 
<dt><b>-f</b><i> textfile</i></dt> 
<dd>Change displayed text, using text in <i>textfile</i> (in UTF-8 encoding).</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
